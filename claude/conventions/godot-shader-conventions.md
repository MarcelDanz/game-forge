# Godot shader conventions

Target Godot 4.7. Check the renderer in `project.godot` before you write a shader. `Forward+`, `Mobile`, and `Compatibility` support different features.

## Files

### 1. Place and name shaders

Put shaders in `shaders/`. One shader per file. Name: `<type>_<category>_<name>.gdshader`, for example `spatial_env_water.gdshader`. Write Godot shading language, not HLSL or raw GLSL.

Start each shader with a comment that gives its purpose, so that a reader knows what it is for.

```glsl
// Water surface with scrolling normals. Used by the lake and river scenes.
shader_type spatial;
```

### 2. Share code in `.gdshaderinc` files

```glsl
// shaders/noise.gdshaderinc
float hash(vec2 p) {
	return fract(sin(dot(p, vec2(12.9898, 78.233))) * 43758.5453);
}

// shaders/spatial_env_sand.gdshader
shader_type spatial;
#include "res://shaders/noise.gdshaderinc"

void fragment() {
	ALBEDO = vec3(hash(UV));
}
```

## Code

### 3. Use uniforms with hints and groups

Put each number that an artist can tune in a `uniform`. Put each other number in a `const`. Comment each calculation that is not obvious.

```glsl
shader_type spatial;

const float TILE_COUNT = 4.0;

group_uniforms surface;
uniform vec3 albedo_color : source_color = vec3(1.0);
uniform sampler2D albedo_texture : source_color, hint_default_white;
uniform float roughness : hint_range(0.0, 1.0) = 0.8;
group_uniforms;

void fragment() {
	ALBEDO = texture(albedo_texture, UV * TILE_COUNT).rgb * albedo_color;
	ROUGHNESS = roughness;
}
```

## Particles and screen effects

### 4. Set the particle limits on purpose

Use `GPUParticles3D` or `GPUParticles2D`. Use CPU particles only when the renderer needs them.

```gdscript
const SPARK_COUNT: int = 32
const SPARK_LIFETIME: float = 0.4
const SPARK_BOUNDS: AABB = AABB(Vector3(-2, -2, -2), Vector3(4, 4, 4))

@onready var _sparks: GPUParticles3D = %Sparks

func _ready() -> void:
	_sparks.amount = SPARK_COUNT
	_sparks.lifetime = SPARK_LIFETIME
	_sparks.visibility_aabb = SPARK_BOUNDS
```

### 5. Use the built-in environment before a custom effect

For scene-wide effects such as glow, use a `WorldEnvironment` node. For a custom screen effect, put the shader on a full-screen `ColorRect`.

```glsl
shader_type canvas_item;

uniform sampler2D screen_texture : hint_screen_texture, filter_linear_mipmap;
uniform float strength : hint_range(0.0, 1.0) = 0.5;

void fragment() {
	vec4 screen = texture(screen_texture, SCREEN_UV);
	float gray = dot(screen.rgb, vec3(0.299, 0.587, 0.114));
	COLOR = vec4(mix(screen.rgb, vec3(gray), strength), screen.a);
}
```

## Easy to miss

### 6. Do not branch on per-pixel data

```glsl
// Wrong
if (UV.y > 0.5) {
	ALBEDO = snow_color;
} else {
	ALBEDO = rock_color;
}

// Right
ALBEDO = mix(rock_color, snow_color, step(0.5, UV.y));
```

### 7. Do work in `vertex()` when you can

```glsl
varying float height;

void vertex() {
	height = VERTEX.y;
}

void fragment() {
	ALBEDO = mix(rock_color, snow_color, smoothstep(2.0, 3.0, height));
}
```

### 8. Do not read a texture in a loop

```glsl
// Wrong
for (int i = 0; i < 16; i++) {
	color += texture(albedo_texture, UV + offsets[i]).rgb;
}

// Right: use a mipmap level for a cheap blur.
color = textureLod(albedo_texture, UV, 3.0).rgb;
```

For a larger blur, use two passes: one horizontal and one vertical. This needs 2N reads, not N×N.

### 9. Give distant textures mipmaps

```glsl
uniform sampler2D albedo_texture : source_color, filter_linear_mipmap;
```

### 10. Use an opaque material when it does the job

```glsl
// Wrong: writing ALPHA makes the material transparent.
ALPHA = 1.0;

// Right: cut out pixels and stay opaque.
if (texture(mask_texture, UV).r < 0.5) {
	discard;
}
```
