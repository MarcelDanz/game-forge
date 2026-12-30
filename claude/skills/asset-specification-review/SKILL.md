---
name: asset-specification-review
description: The check list of the specification step. Start it through asset-review with the phase "specification".
---

# ASSET-SPECIFICATION-REVIEW

Read the asset sheet `lore/art/assets/<id>_<name>.md` and the art documents that it names. Each line passes or fails.

| Line | Fails, for example |
|---|---|
| Each field has a value. `template` can be empty | `height_m:` is empty |
| Each must-have item has a reason, and a check can answer yes or no | `- Cool gear.` |
| The budgets are equal to the art document | The sheet has 40000 triangles, the art document 30000 |
