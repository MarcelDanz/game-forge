#!/usr/bin/env python3
"""Measures where the time of a benchmark run went.

Usage: python3 -I benchmark/analyze-run.py <session folder> [--check]

The session folder is ~/.claude/projects/<workspace>/<session id>. It holds subagents/*.jsonl.
The script reads the transcripts and the agent scripts that they name. It changes nothing.
A "Blender run" includes the time in which the agent waits for a detached Blender job.
A run "with renders" can also build, bake, or export. Thus its time is more than the pure render time.

--check lists the longest shell commands of each class, so that you can examine the classes.
"""
import collections
import datetime
import glob
import json
import os
import re
import sys

# Task number -> process step. Change this for a run with a different story.
STEPS = {
    "plan": "Story plan",
    1: "Model the character", 2: "Model the character",
    3: "Model and paint the props", 4: "Model and paint the props", 5: "Model and paint the props",
    6: "Paint the character",
    7: "Rig and gear", 8: "Rig and gear",
    **{n: "Animation and poses" for n in range(9, 16)},
    "story": "Final review",
}
RENDER, SCRIPT, SHELL, IMAGES, THINK, OTHER = (
    "Blender run with renders", "Blender run without renders", "Other shell command",
    "Study images", "Think and write", "Other tools and waits")
ACTIVITIES = [THINK, IMAGES, RENDER, SCRIPT, SHELL, OTHER]
RUNS_BLENDER = re.compile(r'(Blender|\$\{?\w+\}?)"?\s+(-b\b|--background|--factory-startup|[^\n;|&]*\s--python\b)')


def when(entry):
    return datetime.datetime.fromisoformat(entry["timestamp"].replace("Z", "+00:00")).timestamp()


def scripts_of(command, depth=0):
    """Returns the text of the script files that a command names."""
    variables = dict(re.findall(r'\b(\w+)=([^\s;"\']+)', command))

    def expand(path):
        for _ in range(3):
            path = re.sub(r"\$\{?(\w+)\}?", lambda m: variables.get(m.group(1), m.group(0)), path)
        return path

    folders = [""] + [expand(f) for f in re.findall(r"\bcd\s+([^\s;&|]+)", command)]
    text = ""
    for name in set(re.findall(r'[\w$\{\}./-]+\.(?:py|sh)\b', command)):
        for folder in folders:
            path = os.path.join(folder, expand(name))
            if os.path.isabs(path) and os.path.isfile(path):
                body = open(path, errors="replace").read()
                text += "\n" + body + (scripts_of(body, depth + 1) if depth < 1 else "")
                break
    return text


def classify(name, args):
    if name == "Bash":
        command = args.get("command", "")
        everything = command + scripts_of(command)
        if not RUNS_BLENDER.search(everything):
            return SHELL
        return RENDER if "render.render" in everything else SCRIPT
    if name.startswith("mcp__Blender__execute"):
        return RENDER if "render.render" in args.get("code", "") else SCRIPT
    return OTHER


def read_agent(path):
    events, calls = [], {}
    last_blender = None  # The class of the last Blender job, which a later wait can be for.
    for line in open(path):
        entry = json.loads(line)
        if entry.get("type") not in ("assistant", "user", "attachment") or "timestamp" not in entry:
            continue
        content = (entry.get("message") or {}).get("content")
        blocks = [b for b in content if isinstance(b, dict)] if isinstance(content, list) else []
        time = when(entry)
        events.append((time, entry["type"], blocks))
        for block in blocks:
            if block.get("type") == "tool_use":
                args = block.get("input", {})
                image = block["name"] == "Read" and args.get("file_path", "").lower().endswith((".png", ".jpg"))
                kind = classify(block["name"], args)
                if kind in (RENDER, SCRIPT):
                    last_blender = kind
                elif kind == SHELL and re.search(r"\bsleep \d", args.get("command", "")):
                    kind = last_blender or SHELL
                calls[block["id"]] = dict(
                    start=time, end=None, name=block["name"], image=image,
                    kind=kind, background=bool(args.get("run_in_background")),
                    text=args.get("command") or args.get("code") or "")
            elif block.get("type") == "tool_result" and block.get("tool_use_id") in calls:
                calls[block["tool_use_id"]]["end"] = time
    events.sort(key=lambda e: e[0])
    return events, calls


def split_time(events, calls):
    """Gives each time gap between two events to one activity."""
    total = collections.Counter()
    after_image, open_background = False, None
    for (start, _, blocks), (end, kind, _) in zip(events, events[1:]):
        results = [calls[b["tool_use_id"]] for b in blocks
                   if b.get("type") == "tool_result" and b.get("tool_use_id") in calls]
        if results:
            after_image = any(c["image"] for c in results)
            for call in results:
                if call["background"]:
                    open_background = call["kind"]
        pending = [c for c in calls.values() if c["start"] <= start and c["end"] and c["end"] >= end]
        if pending:
            kinds = {c["kind"] for c in pending}
            activity = next((k for k in (RENDER, SCRIPT, SHELL) if k in kinds), OTHER)
        elif kind == "assistant":
            activity = IMAGES if after_image else THINK
        else:  # The agent waits, for example for a background command.
            activity, open_background = open_background or OTHER, None
        total[activity] += end - start
    return total


def main():
    session, check = sys.argv[1], "--check" in sys.argv
    agents, longest = [], collections.defaultdict(list)
    for path in glob.glob(os.path.join(session, "subagents", "*.jsonl")):
        meta = json.load(open(path[:-6] + ".meta.json"))
        events, calls = read_agent(path)
        description, role = meta["description"], meta["agentType"]
        task = re.search(r"S\d+-T(\d+)", description)
        task = "plan" if role == "planner" else int(task.group(1)) if task else "story"
        work = ("Plan" if role == "planner" else "Review" if role == "art-director"
                else "Fix loop" if "fix loop" in description.lower() else "First work")
        mcp = collections.Counter(c["name"].split("__")[-1] for c in calls.values() if c["name"].startswith("mcp__Blender"))
        agents.append(dict(task=task, work=work, role=role, start=events[0][0], mcp=mcp,
                           time=split_time(events, calls)))
        for call in calls.values():
            if call["name"] == "Bash" and call["end"]:
                longest[call["kind"]].append((call["end"] - call["start"], call["text"][:160].replace("\n", " ")))

    def table(title, key, rows):
        print(f"\n### {title}\n")
        print("| " + " | ".join([key] + ACTIVITIES + ["All"]) + " |")
        print("|" + "---|" * (len(ACTIVITIES) + 2))
        for label, group in rows:
            sums = sum((a["time"] for a in group), collections.Counter())
            cells = [f"{sums[k] / 60:.0f}" for k in ACTIVITIES] + [f"{sum(sums.values()) / 60:.0f}"]
            print("| " + " | ".join([label] + cells) + " |")

    steps = list(dict.fromkeys(STEPS.values()))
    table("Minutes by process step", "Step", [(s, [a for a in agents if STEPS[a["task"]] == s]) for s in steps])
    table("Minutes by agent and work", "Agent and work",
          [(f"{r}, {w.lower()}", [a for a in agents if (a["role"], a["work"]) == (r, w)])
           for r, w in sorted({(a["role"], a["work"]) for a in agents})])
    table("Minutes in the whole run", "Run", [("All agents", agents)])

    print("\n### Blender MCP calls\n\n| Task | Agent and work | Calls |\n|---|---|---|")
    for a in sorted(agents, key=lambda a: a["start"]):
        if a["mcp"]:
            calls = ", ".join(f"{n} {k}" for k, n in a["mcp"].most_common())
            print(f"| {a['task']} | {a['role']}, {a['work'].lower()} | {calls} |")
    if check:
        for kind, items in longest.items():
            print(f"\n== {kind}: {len(items)} commands")
            for seconds, text in sorted(items, reverse=True)[:6]:
                print(f"{seconds:6.0f} s  {text}")


if __name__ == "__main__":
    main()
