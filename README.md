# Claude game forge

A Claude suite for developing video games.

## Requirements

- Claude Code
- Godot >=4.7
- Blender >=5.1 (only for 3D work)
- ComfyUI (only for the texturing step of 3D work, see "ComfyUI")
- `jq` (the hooks need it)
- Git LFS
- `uv` (installs `gdtoolkit` and runs the Blender MCP server)

## Setup

Do the steps for your system. Then install the suite in your game project.

### macOS

1. Install the tools:

   ```bash
   brew install jq git-lfs uv
   uv tool install gdtoolkit==4.8.0
   uv tool update-shell
   ```

2. Install Godot as `/Applications/Godot.app`. The suite finds it there. For a different place, set `GODOT_BIN` to the Godot program:

   ```bash
   export GODOT_BIN=/path/to/Godot.app/Contents/MacOS/Godot
   ```

3. For 3D work, install Blender 5.1 or newer. Blender 4.x is too old for the MCP add-on. If Blender is not at `/Applications/Blender.app`, set `BLENDER_PATH`:

   ```bash
   export BLENDER_PATH=/path/to/Blender.app/Contents/MacOS/Blender
   ```

### Debian server (remote Claude environment)

1. Install the tools. `xvfb` gives a virtual display, because the tests and the game check need a window:

   ```bash
   sudo apt update
   sudo apt install -y git git-lfs jq xvfb curl unzip xz-utils
   curl -LsSf https://astral.sh/uv/install.sh | sh
   uv tool install gdtoolkit==4.8.0
   uv tool update-shell
   ```

   Open a new shell after this step, so that `PATH` has the new commands.

2. Install Godot 4.7 or newer. Download the Linux x86_64 build from `godotengine.org`, unzip it, and set `GODOT_BIN` to the program. Add the line to `~/.bashrc`:

   ```bash
   export GODOT_BIN=$HOME/godot/Godot_v4.7-stable_linux.x86_64
   ```

   `run-tests.sh` uses `xvfb-run` when the shell has no display. A server without a GPU can need the Mesa Vulkan driver (`sudo apt install -y mesa-vulkan-drivers`). Test it with your first test run.

3. For 3D work, install Blender 5.1 or newer. The `apt` package is too old. Download the Linux build from `blender.org`, unpack it, and set `BLENDER_PATH`. Add the line to `~/.bashrc`:

   ```bash
   export BLENDER_PATH=$HOME/blender/blender
   ```

   The Blender MCP server has tools that run Blender in the background (`..._for_cli`). They are not tested on a server. The add-on in a Blender window needs a display.

### ComfyUI (macOS)

ComfyUI is only for the texturing step of the 3D asset pipeline (StableGen, phase 4 of TE2). The install and the start flags are tested on an M1 Max with 32 GB. The StableGen model install is not tested yet. The models need approximately 30 GB of disk space.

1. Install ComfyUI and its command line tools. The workspace is `~/comfy/ComfyUI`. If the installer asks for the GPU, select Apple Silicon. You need `uv` from step 1 of "macOS". If the shell says `command not found: uv`, add Homebrew to the path, then add the same line to `~/.zprofile`:

   ```bash
   eval "$(/opt/homebrew/bin/brew shellenv)"
   ```

   Then install. `uv tool update-shell` puts `comfy` on the path. Open a new shell after it:

   ```bash
   uv tool update-shell
   uv tool install "comfy-cli>=1.14.0"
   comfy --workspace="$HOME/comfy/ComfyUI" install
   comfy set-default ~/comfy/ComfyUI
   ```

2. Install the models and nodes for StableGen with its installer. Package 4 has the SDXL checkpoint (RealVisXL V5.0), IPAdapter, CLIP Vision, the depth ControlNet, the SDXL Lightning LoRA, and the PBR map nodes. Some PBR models download at first use. Run with `--dry-run` first, and read the licenses:

   ```bash
   git clone https://github.com/sakalond/StableGen ~/comfy/StableGen
   python3 ~/comfy/StableGen/installer.py ~/comfy/ComfyUI --python ~/comfy/ComfyUI/.venv/bin/python --packages 4 --dry-run
   ```

   Then run the last command again without `--dry-run`. Install the StableGen add-on in Blender as its README says.

3. Start ComfyUI before you use StableGen. Keep the VAE in FP32. Do not use `--fp16-vae` or `--fp16-unet`, because the images are then black:

   ```bash
   comfy launch --background -- --fp32-vae
   ```

   Stop it with `comfy stop`.

### Install the suite in a game project

1. Clone this repository.
2. Run the install script with the folder of your game project. Use `--dry-run` first to see the changes. The script creates the folder when it does not exist. It copies the files in `claude/` to `.claude/` of the project, and `CLAUDE.md` and `.mcp.json` to the project folder. It adds the ignore lines, starts Git, and sets up Git LFS:

   ```bash
   bash claude/install.sh ~/games/my-game --dry-run
   ```

   ```bash
   bash claude/install.sh ~/games/my-game
   ```

3. Install the gdUnit4 addon, version `v6.2.3` (`github.com/godot-gdunit-labs/gdUnit4`), in `addons/gdUnit4/` of the project. The tests use it. Do this before the project setup story.
4. Commit all files on `main`, with `addons/`. Each story works in a Git worktree, which gets only committed files.
5. Set up the Blender add-on for 3D work. `.mcp.json` has the MCP server with the name `Blender`. Install the add-on from the Blender Lab project (`projects.blender.org/lab/blender_mcp`) and enable it in Blender. Follow its instructions to start the connection. Keep only one MCP server with the name `Blender`. If you set one up in your user settings, remove it or the project one.
6. Start Claude Code in the project folder. Claude Code reads `.claude/settings.json` and `.mcp.json` at the start of a session. Restart it after a change to the hooks. Approve the `Blender` server when Claude Code asks.

### Update a project

Pull the new suite version, then run the install script again on the project. Change the suite only in this repository.

- `.claude/`, `CLAUDE.md`, and `.mcp.json` become copies of the suite. Changed files are overwritten. Other files in `.claude/` are removed, also files that you added.
- The script keeps `.claude/worktrees/`, `.claude/agent-memory*/`, and `.claude/settings.local.json`.
- The script saves no copy. Commit the project before you run it. Git cannot restore a change that you did not commit.
- `--dry-run` shows the changes and writes nothing.

### Git LFS

The install script runs `git lfs track` for `.blend`, `.glb`, `.png`, `.jpg`, `.webp`, `.wav`, and `.ogg`. Commit `.gitattributes` before you commit a binary file. The patterns are case-sensitive. Free GitHub accounts have 10 GiB of LFS storage and 10 GiB of LFS traffic each month.

## Autonomous work

The sandbox is off. Agents can run any command with your user rights. On the server, use a separate user that has no other keys.

The hook `guard.sh` blocks web requests that send data with `curl` or `wget`, force pushes, and access to secret files. It catches mistakes. It is not a complete wall. The Blender MCP server can run any Python code.

`.claude/settings.json` allows the tools, so agents do not ask. It works after you trust the folder, once on each machine. Its `deny` rules block reads of secret files and edits of the settings. Commands that read outside the project can still ask. Use auto mode, which decides most of these.

For pull requests, the project needs a GitHub remote and the `gh` command.

## How a story runs

Documents and the story are on `main`. Each story gets its own branch and worktree in `.claude/worktrees/`. All tasks run there. When all reviews pass, the branch is pushed, a pull request is opened, and the worktree is removed. You merge the pull request. A story that fails is thrown away and started again, at most three times. An asset task is different: `asset-pipeline` continues with fix loops and does not start again.

## Art style and concept of 3D assets

Each of them is a mood board: images from the internet, each with one sentence that says what to take and why. The agents search the images. You accept, reject, and change them on a local page, and can add your own. See [the mood board conventions](claude/conventions/mood-board-conventions.md), [the style guide](claude/conventions/style-guide-conventions.md), and [the asset concept](claude/conventions/asset-concept-conventions.md). To make concept art yourself, without agents, follow [the process for humans](claude/conventions/asset-concept-process-human.md).

## Reference images

The art director and the game designer list the reference images that they need in `lore/art/references.md` and `lore/game-design/references.md`. You find each image, save it at the path in the entry, and tick the box. Commit and push the files to `main` before the story starts.

## Folders

- `claude/`: the suite source. In a game project, these files are in `.claude/`.
- `claude/rules/`: short rules that load in every session.
- `claude/conventions/`: longer conventions. An agent or skill reads them on request.
- `claude/skills/`, `claude/agents/`, `claude/hooks/`: the suite.
- `benchmark/`: benchmark inputs and results. Git ignores all other folders in it.
- `lore/`: design documents and requirements documents.
- `saga/`: task lists for user stories.
