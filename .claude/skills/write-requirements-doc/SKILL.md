---
name: write-requirements-doc
description: Use this skill when you write or change an art, audio, or technical requirements document in lore/. It gives the file format and the IDs.
related: [write-design-doc]
---

# WRITE-REQUIREMENTS-DOC

## Files and IDs

| Folder | Document ID | Owner |
|---|---|---|
| `lore/art/` | `AR<number>` | `art-director` |
| `lore/audio/` | `AU<number>` | `sound-director` |
| `lore/tech/` | `TE<number>` | `tech-lead` |

One file for one topic, for example `lore/art/AR2-characters.md`. A requirement ID is `AR2-R1`.

## Format

```markdown
# AR2: Characters

Status: draft | accepted
Serves: GD1 (pillars 1, 2)
<!-- The design documents and pillars that lead to these requirements. -->
Related: GD3, TE1

## Goal
<!-- What the requirements must achieve for the player. One short paragraph. -->

## Requirements
AR2-R1: The player character has a clear silhouette against each background.
Reason: The player must find the character quickly in a fight.

AR2-R2: A character model has at most 8000 triangles.
Reason: The scene must hold many enemies on the target hardware.
<!-- One condition and one result each, so that a check is possible. Each has a reason. Numbers are correct here: they are limits, not tuning values. -->

## References
<!-- Images, games, or sounds, and what we take from each one. -->

## Open questions
<!-- Questions for the user. Remove the section when empty. -->
```

## Reference list

The user finds the reference images. You write the list of the references that you need. The list is `lore/art/references.md`. `game-designer` keeps a list in `lore/game-design/references.md` in the same format.

```markdown
# Reference list: art

- [ ] AR-REF1: Painted forest at dusk
  File: lore/art/references/AR-REF1_forest-dusk.png
  Need: A wide view with warm light and soft shapes.
  Why: Sets the mood of the calm world (GD1, pillar 3).

- [x] AR-REF2: Cold ruin in a fight
  File: lore/art/references/AR-REF2_ruin-fight.jpg
  Need: Cold colors and hard shadows.
  Why: Sets the look of danger (AR1).
```

- The user ticks `[x]` when the file is in place.
- The file name is the ID, an underscore, and a short name. Use `png`, `jpg`, or `webp`.
- One entry asks for one image. Say what the image must show and why.
- Add an entry only for a reference that you need now.
- Before you use a reference, look at the image. In check mode, list each ticked entry that has no file, and each file that has no entry.

## Rules

1. Set the status to `accepted` only after the user accepts the document. Do not accept a document that has an unverified assumption.
2. Do not change an accepted document without the approval of the user.
3. `planner` and the builders cite the requirement ID.
4. Mark each statement that the user did not give with `(guess)`. The user removes the mark when they accept it.
