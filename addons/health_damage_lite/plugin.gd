@tool
extends EditorPlugin

func _enable_plugin() -> void:
	add_autoload_singleton("HealthSystem", "res://addons/health_damage_lite/health_system.gd")

func _disable_plugin() -> void:
	remove_autoload_singleton("HealthSystem")
