# Godot conventions

Target Godot 4.7. Use GDScript only. Do not use C#.

## Code

### 1. Type all code

Type variables, parameters, return values, and arrays.

```gdscript
# Wrong
var items = []
func add(item):
	items.append(item)

# Right
var items: Array[Item] = []

func add(item: Item) -> void:
	items.append(item)
```

Turn on these warnings in `project.godot`:

```ini
[debug]

gdscript/warnings/untyped_declaration=1
gdscript/warnings/unsafe_property_access=1
gdscript/warnings/unsafe_method_access=1
gdscript/warnings/unsafe_call_argument=1
```

### 2. Use named constants

```gdscript
# Wrong
velocity = direction * 20.0

# Right
const DASH_SPEED: float = 20.0

velocity = direction * DASH_SPEED
```

### 3. Keep code small

A file has less than 800 lines. A function has less than 50 lines. Nesting has 4 levels or less. Return early to remove nesting.

```gdscript
# Wrong
func take_hit(damage: int) -> void:
	if not is_invulnerable:
		if damage > 0:
			health -= damage

# Right
func take_hit(damage: int) -> void:
	if is_invulnerable or damage <= 0:
		return
	health -= damage
```

### 4. Call down, signal up

A parent calls methods on a child. A child sends a signal. Do not use a signal when you need a return value.

```gdscript
# health.gd (child)
signal depleted

func take_damage(amount: int) -> void:
	_current -= amount
	if _current <= 0:
		depleted.emit()

# player.gd (parent)
@onready var _health: Health = %Health

func _ready() -> void:
	_health.depleted.connect(_on_health_depleted)

func take_hit(damage: int) -> void:
	_health.take_damage(damage)  # Call down.

func _on_health_depleted() -> void:  # Signal up.
	queue_free()
```

### 5. Declare signals with types and past tense

Connect signals in code in `_ready()`, not in the editor.

```gdscript
# Wrong
signal damage(x)

# Right
signal damaged(amount: int)
```

### 6. Check references after `await`

Another node can be freed while the function waits.

```gdscript
func attack(target: Enemy) -> void:
	await _animation_player.animation_finished
	if not is_instance_valid(target):
		return
	target.take_hit(ATTACK_DAMAGE)
```

## Architecture

### 7. Prefer composition to inheritance

```text
# Wrong: Entity > Actor > FightingActor > Player

# Right
Player (CharacterBody3D)
├── Health
├── Hitbox
└── DashAbility
```

### 8. Make each scene self-contained

A scene does not depend on its parent. The parent gives it what it needs.

```gdscript
# Wrong
@onready var _player: Player = get_parent().get_node("Player")

# Right
@export var target: Node3D
```

### 9. Put data in `Resource` classes

Do not use dictionaries for structured data. Call `duplicate()` when each instance changes its own data.

```gdscript
# enemy_stats.gd
class_name EnemyStats
extends Resource

@export var max_health: int = 100
@export_range(0.0, 20.0) var move_speed: float = 4.0

# enemy.gd
@export var stats: EnemyStats

func _ready() -> void:
	stats = stats.duplicate()
```

### 10. Use few autoloads

An autoload holds no reference to a node in a scene.

```gdscript
# events.gd (autoload "Events")
# Wrong
var player: Player

# Right
signal player_died
```

## Performance habits

### 11. Keep `_process()` cheap

Do not call `get_node()` in `_process()`. Turn off `_process()` when it is not in use.

```gdscript
# Wrong
func _process(delta: float) -> void:
	get_node("Sprite").rotate_y(delta)

# Right
@onready var _sprite: Sprite3D = %Sprite

func _ready() -> void:
	set_process(false)

func start_spin() -> void:
	set_process(true)

func _process(delta: float) -> void:
	_sprite.rotate_y(delta)
```

## Scene and resource files

### 12. Never invent a `uid://` value

In a hand edit, leave out `uid`. The editor or a headless import adds it.

```ini
# Wrong
[ext_resource type="Script" uid="uid://abc123" path="res://scripts/player.gd" id="1"]

# Right
[ext_resource type="Script" path="res://scripts/player.gd" id="1"]
```

### 13. Keep `.uid` files with their scripts

Never edit or delete a `.uid` file. Move it together with its script.

```bash
git mv scripts/dash.gd scripts/abilities/dash.gd
git mv scripts/dash.gd.uid scripts/abilities/dash.gd.uid
```

### 14. Import after a hand edit

Run this after a hand edit of a `.tscn` or `.tres` file:

```bash
bash .claude/scripts/godot.sh --headless --path . --import
```

### 15. Do not edit cell data

Do not edit `TileMapLayer` or `GridMap` cell data by hand. Use the editor or a script.

## Easy to miss

### 16. Make movement depend on `delta`

```gdscript
# Wrong: the speed depends on the frame rate.
position.x += DASH_STEP

# Right
position.x += DASH_SPEED * delta
```

### 17. Make no new objects in hot paths

```gdscript
# Wrong: each frame makes a new object.
func _physics_process(_delta: float) -> void:
	var query := PhysicsRayQueryParameters3D.new()

# Right: make it one time.
var _query := PhysicsRayQueryParameters3D.new()
```

### 18. Handle empty and null states

```gdscript
# Wrong: fails when no enemy exists.
var target: Enemy = enemies[0]

# Right
if enemies.is_empty():
	return
var target: Enemy = enemies[0]
```

### 19. Free what you remove

```gdscript
# Wrong: the node leaves the tree and stays in memory.
remove_child(bullet)

# Right
bullet.queue_free()
```

### 20. Keep game state out of the UI

```gdscript
# Wrong: the health bar holds the health.
health_bar.health -= damage

# Right: the health node holds it. The health bar listens.
health.damaged.connect(health_bar.on_damaged)
```

### 21. Let a test control hidden inputs

A test must be able to set random values, time, and other inputs.

```gdscript
# Wrong: a test cannot control the random value.
var damage: int = randi_range(1, 10)

# Right: the test sets the seed.
@export var rng_seed: int = 0
var _rng := RandomNumberGenerator.new()

func _ready() -> void:
	_rng.seed = rng_seed

func roll_damage() -> int:
	return _rng.randi_range(MIN_DAMAGE, MAX_DAMAGE)
```

## Done checklist

- The code is typed.
- The names are clear.
- The size limits hold.
- `gdformat` and `gdlint` pass.
- All tests pass.
