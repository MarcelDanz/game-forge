---
name: tdd-godot
description: Use this skill when you write a test or implement a task with TDD. It gives the RED, GREEN, REFACTOR workflow and the gdUnit4 patterns for integration tests and E2E tests.
---

# TDD-GODOT

Read `.claude/conventions/tdd-conventions.md` first. Obey it.

Test framework: gdUnit4 
Check each gdUnit4 call in this skill against the installed addon version before you use it.

## When to use

- You implement a task from `saga/`.
- You write or change a test.
- You fix a bug. Write the failing test first.

## Related skills

- `run-tests`: the commands that run the tests.

## Workflow

```
RED       Write a failing test first.
GREEN     Write the minimum code that passes the test.
REFACTOR  Improve the code. Keep all tests green.
REPEAT    Do the next acceptance criterion.
```

### RED: write the failing test

1. Write the test for one acceptance criterion.
2. Add only the stub that the test needs to load. The stub does nothing.
3. Run the test. It must fail on the assertion. A script error is not a valid failure.
4. Read the failure message. It must show the expected value and the wrong actual value.

Example integration test. It uses the real player scene, real input, and real physics.

```gdscript
# File: test/integration/test_player_dash.gd
# Criterion: <ID of the acceptance criterion>
# Level: integration
extends GdUnitTestSuite

func test_dash_moves_player_forward() -> void:
	# Given
	var runner := scene_runner("res://test/fixtures/player_on_flat_ground.tscn")
	var player: Node3D = runner.scene().get_node("Player")
	var start_x: float = player.global_position.x
	var expected_min_distance: float = 4.0
	# When
	runner.simulate_action_press("dash")
	await runner.await_input_processed()
	await runner.simulate_frames(30)
	# Then
	var actual_distance: float = player.global_position.x - start_x
	assert_float(actual_distance).is_greater(expected_min_distance)
```

Example stub (`player.gd`). The test fails because the distance is 0.

```gdscript
func _physics_process(_delta: float) -> void:
	pass
```

### GREEN: make the test pass

Write the simplest code that passes. The code can be crude. The next acceptance criterion forces a more general solution.

```gdscript
const DASH_SPEED: float = 20.0

func _physics_process(delta: float) -> void:
	if Input.is_action_pressed("dash"):
		global_position.x += DASH_SPEED * delta
```

Run the test. It must pass.

### REFACTOR: improve the code

Refactor only when all tests pass. Run all tests after each change. If a test fails, undo the last change.

### REPEAT

Do the next acceptance criterion in the task.

## E2E test pattern

An E2E test loads the real main scene. It sends input like a player. It waits for a signal or for frames.

```gdscript
# File: test/e2e/test_level_01_completion.gd
# Criterion: <ID of the acceptance criterion>
# Level: e2e
extends GdUnitTestSuite

func test_player_completes_level_01() -> void:
	# Given
	var runner := scene_runner("res://scenes/main.tscn")
	var expected_signal: String = "level_completed"
	var timeout_ms: int = 10000
	# When
	runner.simulate_action_press("move_forward")
	await runner.await_input_processed()
	# Then
	await runner.await_signal(expected_signal, [], timeout_ms)
```

The test fails if the signal does not arrive before the timeout.

## Test folders

- `test/integration/`: integration tests.
- `test/e2e/`: E2E tests.
- `test/fixtures/`: scenes and builders for the Given step. This folder holds no tests.

## Fixtures

A fixture is a scene in `test/fixtures/`. It holds the module with its real collaborators. Each test loads its own fixture with `scene_runner(path)`. Put shared setup in the fixture scene. Do not put shared state in the test script.

## Several cases for one acceptance criterion

Use a parameterized test when one criterion has several pairs of input and expected result. Name each expected result with the prefix `expected_`.

```gdscript
# Criterion: <ID of the acceptance criterion>
# Level: integration
extends GdUnitTestSuite

func test_armor_reduces_damage(armor: int, expected_damage: int, test_parameters := [
	[0, 10],
	[5, 5],
]) -> void:
	# Given
	var runner := scene_runner("res://test/fixtures/target_dummy.tscn")
	var target: Node = runner.scene().get_node("Target")
	target.armor = armor
	# When
	target.take_hit(10)
	# Then
	assert_int(target.last_damage_taken).is_equal(expected_damage)
```

## Waiting

- Wait for frames: `await runner.simulate_frames(30)`.
- Wait for a signal: `await runner.await_signal("name", [], timeout_ms)`.
- Never wait for seconds.

## DO and DON'T

DO:
- Write the test first.
- Run the failing test before you write the code.
- Name each test `test_<behavior>`.
- Make each test build its own fixture.

DON'T:
- Use a timer or `sleep` in a test.
- Share state between tests.
- Use a double for a game module.
- Assert on private fields.
- Change a test to make it pass.
