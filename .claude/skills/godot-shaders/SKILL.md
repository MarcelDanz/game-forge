---
name: godot-shaders
description: Use this skill when you write or change a .gdshader or .gdshaderinc file, or a particle or screen effect in Godot. It gives the workflow and the check.
reads: [.claude/conventions/godot-shader-conventions.md]
---

# GODOT-SHADERS

Read `.claude/conventions/godot-shader-conventions.md` first. Obey it.

## Workflow

1. Read the renderer in `project.godot`.
2. Write the shader or the effect.
3. Run the check.

## Check

1. Run the scene that uses the shader. Read the output. The output must show no shader error.
2. `gdlint` does not check shader files.
3. A test cannot judge the look. The `tester` agent checks it.
