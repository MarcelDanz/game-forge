#!/usr/bin/env python3
"""The images of a mood board: get them, and let the user mark them.

photos.py review <folder> [--port]  show the page. It ends when the user presses Save

candidates.json is a list of entries: file, group, reason. The file is in <folder>/candidates/. The
reason is one sentence: why the image was chosen and what to take from it. The user accepts or rejects
each image on the page. Then each image is in <folder>/accepted/ or <folder>/rejected/, so no image is
lost. <folder>/photos.md lists the accepted images with their sentences, and the rejected images with
the rejection reasons.
"""
import argparse
import base64
import http.server
import json
import os
import re
import shutil
import threading

PLACES = {"yes": "accepted", "no": "rejected", "": "candidates"}
TYPES = {b"\xff\xd8\xff": ".jpg", b"\x89PNG": ".png", b"RIFF": ".webp"}


def load():
    with open(os.path.join(folder, "candidates.json")) as f:
        return json.load(f)


def save(items):
    with open(os.path.join(folder, "candidates.json"), "w") as f:
        json.dump(items, f, indent=1)
    rows = []
    for title, mark, label, key in (("Accepted", "yes", "Reason", "reason"), ("Rejected", "no", "Why rejected", "rejection")):
        rows += ["", f"# {title} images", "", f"| File | Group | {label} |", "|---|---|---|"]
        for i in items:
            if i.get("mark") == mark:
                cells = [f"{PLACES[mark]}/{i['file']}", i.get("group", ""), i.get(key, "")]
                rows.append("| " + " | ".join(str(c).replace("|", "/").replace("\n", " ") for c in cells) + " |")
    with open(os.path.join(folder, "photos.md"), "w") as f:
        f.write("\n".join(rows[1:]) + "\n")


def extension(data):
    return next((ext for start, ext in TYPES.items() if data.startswith(start)), None)


def new_name(items, prefix, group, ext):
    start = prefix + re.sub(r"[^A-Za-z0-9-]", "-", group)
    names = [i.get("file", "") for i in items]
    for place in PLACES.values():
        if os.path.isdir(os.path.join(folder, place)):
            names += os.listdir(os.path.join(folder, place))
    used = [re.match(re.escape(start) + r"_(\d+)\.", name) for name in names]
    number = 1 + max((int(match[1]) for match in used if match), default=0)
    return f"{start}_{number:02}{ext}"


def broken(items):
    """The entries that the page cannot show: a bad file name, or no file."""
    return [str(i.get("file")) for i in items
            if not re.fullmatch(r"[\w-]+\.(?:jpg|png|webp)", i.get("file") or "")
            or not os.path.isfile(os.path.join(folder, PLACES.get(i.get("mark", ""), "candidates"), i["file"]))]


def apply(marked):
    """Take over the marks of the page, and move each photo to its folder."""
    items = load()
    for new in marked:  # check first, so that a refused save changes nothing
        name = new.get("name") or new.get("file", "an image")
        if new.get("data") and not extension(base64.b64decode(new["data"].split(",", 1)[1])):
            raise ValueError(f"{name} is not a jpg, png, or webp file. Remove it and save again")
        if new.get("mark") not in ("yes", "no"):
            raise ValueError(f"{name} has no mark. Accept or reject it and save again")
        if new["mark"] == "yes" and not new.get("reason", "").strip():
            raise ValueError(f"{name} is accepted and has no sentence. Write one and save again")
    known = {i["file"]: i for i in items}
    for new in marked:
        item = known.get(new.get("file"))
        if new.get("data"):  # an image that the user adds
            data = base64.b64decode(new["data"].split(",", 1)[1])
            item = {"group": new["group"]}
            item["file"] = new_name(items, "user_", new["group"], extension(data))
            os.makedirs(os.path.join(folder, "candidates"), exist_ok=True)
            with open(os.path.join(folder, "candidates", item["file"]), "wb") as f:
                f.write(data)
            items.append(item)
        if not item or new.get("mark", "") not in PLACES:
            continue
        old_place, place = PLACES[item.get("mark", "")], PLACES[new.get("mark", "")]
        item.update({k: new.get(k, "") for k in ("mark", "reason", "rejection")})
        if old_place != place:
            os.makedirs(os.path.join(folder, place), exist_ok=True)
            shutil.move(os.path.join(folder, old_place, item["file"]), os.path.join(folder, place, item["file"]))
    save(items)
    return items


PAGE = """<!doctype html><meta charset="utf-8"><title>Mark the images</title>
<style>
body{font:14px system-ui;margin:0 0 80px;padding:0 16px;background:#1b1d1f;color:#eee}
.grid{display:grid;grid-template-columns:repeat(auto-fill,minmax(240px,1fr));gap:12px}
.card{background:#26292c;border-radius:8px;padding:8px;border:3px solid transparent}
.yes{border-color:#3fae5a}.no{border-color:#b84a4a}.rejection{display:none}.no .rejection{display:block}
img{width:100%;height:170px;object-fit:contain;cursor:zoom-in}
textarea{width:100%;box-sizing:border-box;background:#111;color:#eee;border:1px solid #444}
button{margin:4px 6px 0 0;padding:6px 10px}footer{position:fixed;bottom:0;left:0;right:0;background:#000;padding:12px 16px}
</style>
<h1>Mark the images</h1>
<p>Accept or reject each image. Each sentence says why the image is here and what to take from it: change it if it is not right. Add your own images below each group, each with its sentence. Then press <b>Save</b>.</p>
<main></main><footer><button id="save">Save</button><span id="state"></span></footer>
<script>
const items=ITEMS;
const el=(t,p={},...k)=>{const e=Object.assign(document.createElement(t),p);e.append(...k);return e};
const count=()=>{document.getElementById('state').textContent=[...new Set(items.map(i=>i.group))].map(g=>g+": "+items.filter(i=>i.group===g&&i.mark==="yes").length+" accepted").join("   ")};
function card(i){
  const c=el('div',{className:'card '+(i.mark||'')});
  const src=i.data||`/photo/${i.mark==='yes'?'accepted':i.mark==='no'?'rejected':'candidates'}/${i.file}`;
  const why=el('textarea',{value:i.reason||'',placeholder:'What to take, and why? One sentence.',oninput:()=>i.reason=why.value});
  const not=el('textarea',{className:'rejection',value:i.rejection||'',placeholder:'Why rejected? (optional)',oninput:()=>i.rejection=not.value});
  const set=m=>()=>{i.mark=m;c.className='card '+m;count()};
  c.append(el('img',{src,onclick:()=>window.open(src)}),why,el('button',{textContent:'Accept',onclick:set('yes')}),el('button',{textContent:'Reject',onclick:set('no')}),not);
  if(i.data)c.append(el('button',{textContent:'Remove',onclick:()=>{items.splice(items.indexOf(i),1);c.remove();count()}}));
  return c;
}
for(const g of new Set(items.map(i=>i.group))){
  const grid=el('div',{className:'grid'},...items.filter(i=>i.group===g).map(card));
  const file=el('input',{type:'file',accept:'.jpg,.jpeg,.png,.webp',multiple:true,onchange:()=>{for(const f of file.files){const r=new FileReader();r.onload=()=>{const i={group:g,name:f.name,data:r.result,mark:'yes',reason:''};items.push(i);grid.append(card(i));count()};r.readAsDataURL(f)}}});
  document.querySelector('main').append(el('h2',{textContent:g}),grid,el('p',{},'Add your images: ',file));
}
count();
document.getElementById('save').onclick=async()=>{
  const r=await fetch('/save',{method:'POST',headers:{'Content-Type':'application/json'},body:JSON.stringify(items)});
  document.getElementById('state').textContent=r.ok?"Saved. Tell Claude that you are done.":"Save failed: "+await r.text();
};
</script>
"""


class Page(http.server.BaseHTTPRequestHandler):
    def reply(self, code, data=b"", kind="text/plain"):
        self.send_response(code)
        self.send_header("Content-Type", kind)
        self.send_header("Content-Length", str(len(data)))
        self.end_headers()
        self.wfile.write(data)

    def local(self):
        return self.headers.get("Host", "").split(":")[0] in ("127.0.0.1", "localhost")

    def do_GET(self):
        photo = re.fullmatch(r"/photo/(candidates|accepted|rejected)/([\w-]+\.(?:jpg|png|webp))", self.path)
        if not self.local():
            self.reply(403)
        elif self.path == "/":
            data = json.dumps(load()).replace("<", "\\u003c")
            self.reply(200, PAGE.replace("ITEMS", data, 1).encode(), "text/html; charset=utf-8")
        elif photo and os.path.isfile(os.path.join(folder, photo[1], photo[2])):
            with open(os.path.join(folder, photo[1], photo[2]), "rb") as f:
                self.reply(200, f.read(), "image/" + photo[2].rsplit(".", 1)[1].replace("jpg", "jpeg"))
        else:
            self.reply(404)

    def do_POST(self):
        if not self.local() or self.path != "/save" or self.headers.get("Content-Type") != "application/json":
            return self.reply(403)
        try:
            items = apply(json.loads(self.rfile.read(int(self.headers["Content-Length"]))))
        except ValueError as error:
            return self.reply(400, f"{error}.".encode())
        self.reply(204)
        for place in ("yes", "no", ""):
            print(PLACES[place], sum(1 for i in items if i.get("mark", "") == place), flush=True)
        threading.Thread(target=self.server.shutdown).start()

    def log_message(self, *args):
        pass


parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
parser.add_argument("command", choices=["review"])
parser.add_argument("folder")
parser.add_argument("--port", type=int, default=8010)
opt = parser.parse_args()
folder = os.path.abspath(opt.folder)
if broken(load()):
    parser.error("no image file, or a bad file name: " + ", ".join(broken(load())))
server = http.server.ThreadingHTTPServer(("127.0.0.1", opt.port), Page)
print(f"Open http://127.0.0.1:{opt.port}/", flush=True)
server.serve_forever()
