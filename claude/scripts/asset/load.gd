# Load each model into a scene and play each of its animations. Run it through asset.sh load.
extends SceneTree


func _initialize() -> void:
	var failed := false
	for path: String in OS.get_cmdline_user_args():
		var packed := ResourceLoader.load(path) as PackedScene
		if packed == null:
			printerr("LOAD FAIL: %s is not a scene that Godot can load." % path)
			failed = true
			continue
		var model := packed.instantiate()
		root.add_child(model)
		await process_frame
		var clips := 0
		for player: AnimationPlayer in model.find_children("*", "AnimationPlayer", true, false):
			for clip in player.get_animation_list():
				player.play(clip)
				await process_frame
				player.advance(player.current_animation_length)
				clips += 1
		print("LOAD PASS: %s, %d animations" % [path, clips])
		model.queue_free()
		await process_frame
	quit(1 if failed else 0)
