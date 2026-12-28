---
name: write-design-doc
description: Use this skill when you write or change a game design document in lore/game-design/. It gives the file format, the ID format, and the rules for the vision document and the system documents.
---

# WRITE-DESIGN-DOC

Use this skill to write one game design document. All documents in `lore/game-design/` together form the game design bible. `game-designer` owns them.

## Files and IDs

- One file for one topic. Example: `lore/game-design/GD3-player-dash.md`.
- Document ID: `GD<number>`. Use the next free number. `GD1` is the vision document.
- Mechanic ID: `GD3-M1`. Dynamic ID: `GD3-D1`.
- Use the MDA model. Mechanics are the actions and the systems that the game provides. Dynamics are the behavior that comes from the mechanics when the player plays. Aesthetics are the feelings of the player.

## Format of a system document

```markdown
# GD3: Player dash

Status: draft | accepted | implemented
Serves: GD1 (pillars 1, 3)
Related: <IDs of other documents>

## Aesthetics
<What the player feels. Which Quantic Foundry motivation the system serves. Why the system exists.>

## Mechanics
GD3-M1: When the player presses dash, the player moves forward much faster than they can run.
Intent: Give the player a fast way to cross gaps and to dodge attacks.

GD3-M2: While the dash runs, the player takes no damage.
Intent: Make the dash a reward for good timing, not a risk.

## Dynamics
GD3-D1: The player uses the dash to dodge a heavy attack at the last moment.

## Edge cases
<Cases where a player can break or exploit a mechanic, and what must happen.>

## Game feel
<!-- Optional. Use it for a system where the feel is the goal. -->
Reference: <A game or system that feels right, and why.>
Anti-reference: <A game or system that feels wrong, and why.>
Checks: <Statements that a test can check. Example: "The player can start a dash in the frame after a jump lands.">

## Tuning
<!-- Optional. Use it for a very small number of systems. Include it only when the user decided before that the system needs fixed formulas or values. -->
GD3-T1: Dash distance = 4 m. The user chose this value so that the dash crosses the widest gap.

## Look and Feel
<What the system needs to look and sound right. Short.>

## Open questions
<Questions that the user must answer. Remove the section when empty.>
```

## Format of the vision document (GD1)

The header has `Status` and `Related`. It has no `Serves` line.

```markdown
# GD1: Vision

Status: draft
Related: none

## Overview
Description: A calm, painted adventure about exploring a ruined world with fast and precise movement.
<!-- One line. A reader must understand the game from this line alone. -->

Hook: Dash through a ruined world that you paint with each step.
<!-- One sentence. It states what makes the game different from the reference games. -->

Core fantasy: You are a capable explorer who moves through danger with ease.
<!-- One sentence. It states what the player pretends to be and do. -->

Reference games:
- <Game>: <what we take from it>
<!-- List the games that are close to ours. Say what we take from each one and what we do not. -->

## Aesthetics
Target audience: Adults aged 18 to 35, any gender, who like exploration and precise action. They play in short sessions.
<!-- One sentence. Give the age, the gender, and other demographics. The list below gives the detail. -->

Motivations (Quantic Foundry, most important first):
1. Challenge (Mastery): The player masters precise movement and combat. Each fight tests skill and rewards practice.
2. Discovery (Creativity): The player finds hidden places on side paths. Curiosity pays off.
3. Excitement (Action): Fast dashes and close fights give quick, tense moments.
4. Fantasy (Immersion): The player lives in a calm, painted world as a capable explorer.
<!-- List only the motivations that the game serves. Do not list the others. Put the most important first. Give each one a short excerpt of how the game serves it. -->

Mood: Calm and curious in the world. Tense in a fight.

## Look and Feel
The world looks painted, with warm colors. Danger uses cold colors. The world sounds quiet and natural. A fight adds sharp, rhythmic sounds. The art and audio documents give the details.

## Pillars
1. Movement is a joy. Moving through the world feels good by itself.
   Test: When movement and story pace conflict, we choose movement.
2. Each fight is a short and clear test of skill.
   Test: When a fight can be long or short, we choose short.
3. The world rewards curiosity. A side path always gives something.
   Test: When a side path costs time or gives a reward, we choose the reward.
<!-- Write three to five pillars. Put the most important first. When two pillars conflict, the higher one wins. A pillar is one short statement of an experience that the game must always give. The Test line settles a conflict ("When X and Y conflict, we choose X"). Each system document names the pillars that it serves. If a mechanic serves no pillar, change it or remove it. -->

## Anti-pillars
- No crafting. It slows the movement and the fights (pillars 1 and 2).
<!-- List what the game will not do, and which pillar it would hurt. -->

## Out of scope
- Multiplayer.
<!-- List the features that the user decided to leave out. -->

## Game feel
Reference: <A game that feels right, and why.>
Anti-reference: <A game that feels wrong, and why.>
Checks: <Statements that a test can check.>

## Core loop
- Second to second: The player moves, dashes, and strikes.
- Minute to minute: The player explores a place and finds a threat or a gap. The player uses movement and combat to pass it.
- Hour to hour: The reward opens the next place.
<!-- One line for each time layer. -->

## Open questions
<Questions that the user must answer. Remove the section when empty.>
```

The example is only an example. Do not copy its content.

## Reference list

The user finds the reference images. You write the list in `lore/game-design/references.md`, with the images in `lore/game-design/references/`. Use the same format as the art list (the section "Reference list" in `.claude/skills/write-requirements-doc/SKILL.md`), with the ID prefix `GD-REF`. Example: `GD-REF1_dash-feel.png`.

## Rules

1. Write each mechanic so that a test can check it. A mechanic has one condition and one result.
2. Write no numbers in mechanics and dynamics. Use words like "much faster" and "a short time". `planner` sets the numbers in the tasks. The only exception is the optional `Tuning` section. Add it only when the user decided before that a value or a formula is fixed. Most documents have no `Tuning` section. Never invent a value for it.
3. Give each mechanic an `Intent` line. It states why the mechanic exists.
4. Write what the player sees and does. Do not write how the code works.
5. Set the status to `accepted` only after the user accepts the document.
6. Do not edit an accepted document without the approval of the user.
7. `planner` uses the mechanics as the source for acceptance criteria. The criterion names the mechanic ID. A tuning value (`GD3-T1`) is the source for a number in a task.
8. Mark each statement that the user did not give with `(guess)`. The user removes the mark when they accept it.
