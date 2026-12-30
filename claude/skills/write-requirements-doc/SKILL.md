---
name: write-requirements-doc
description: Use this skill when you write or change an art, audio, or technical requirements document in lore/. It gives the file format and the IDs.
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

Format: `.claude/conventions/reference-list-conventions.md`.

## Rules

1. Set the status to `accepted` only after the user accepts the document. Do not accept a document that has an unverified assumption.
2. Do not change an accepted document without the approval of the user.
3. `planner` and the builders cite the requirement ID.
4. Mark each statement that the user did not give with `(guess)`. The user removes the mark when they accept it.
