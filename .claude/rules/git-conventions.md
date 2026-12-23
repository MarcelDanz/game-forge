# Git conventions

## Commit rules

- Commit only when the build passes and all tests pass.
- Never commit unfinished work.
- Make one commit for one logical change. 
- Each agent commits the files that it creates or changes. The main session does not commit. The only exception: the script `task.sh` commits a status change in `saga/`.
- Commit the `.import` and `.uid` files that Godot makes for your files.
- Never commit a secret, such as a key, a token, or a `.env` file.
- Work on a feature branch. Never commit on `main`. Name it `<type>/<short-name>`. Example: `feat/player-dash`.

## Commit message format

```
<type>(<scope>): <description>

<body>

<footer>
```

- `type`: use one of `feat`, `fix`, `refactor`, `docs`, `style`, `test`, `chore`, `build`.
- `scope`: the game area that the change affects. Examples: `player`, `combat`, `ui`.
- `description`: what the commit does. Use the imperative. Use 50 characters or less.
- `body`: why the change is necessary. Never write how. Use the imperative. The body is required for `feat` and `fix`. The body is optional for the other types.
- `footer`: the three lines below. Do not add a `Co-authored-by` line.

## Footer

```
Agent: <name of the agent that made the commit>
Agent-Model: <model ID of that agent>
Triggered-by: <ID of the task or story in saga/. For a document change outside a task: the document ID>
```

## Example

```
feat(player): add dash

Give the player a fast move to cross gaps and dodge attacks.

Agent: godot-dev
Agent-Model: claude-sonnet-5-5
Triggered-by: S3-T2
```

## Pull requests

- Open one PR for one feature. The PR uses the feature branch.
- Open the PR only when the build passes and all tests pass.
- Before you ask for review: all automated checks pass, no merge conflict exists, and the branch is up to date with the target branch.
- Title: `<type>(<scope>): <description>`. Use the same rules as for a commit description.

### PR body

```
## Summary
<Why the feature is necessary. Use the imperative. Never write how.>

## Tasks
- <ID of the task in saga/>: <description>

## Acceptance criteria
- <ID of the criterion>: <integration or e2e>: pass

## Review
- godot-reviewer: <approved or findings fixed>
- tester: <result of the E2E run and the game check>
```
