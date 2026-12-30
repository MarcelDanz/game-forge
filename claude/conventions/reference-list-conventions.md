# Reference list conventions

The format of `lore/art/references.md` and `lore/game-design/references.md`.

The user supplies the reference images. They can come from any source, also from an image service. You write the list of the references that you need. The mood board and the asset references of a 3D asset follow `asset-concept-conventions.md` instead: real photos only. `art-director` keeps `lore/art/references.md` with the ID prefix `AR-REF`. `game-designer` keeps `lore/game-design/references.md` with the ID prefix `GD-REF`, and the images in `lore/game-design/references/`.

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
