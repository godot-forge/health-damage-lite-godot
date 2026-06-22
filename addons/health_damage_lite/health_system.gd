## HealthSystem Lite — max 4 damage types, no armor layers, no status effects.
## Upgrade to PRO for unlimited types, armor, lifesteal, DOT, stun, slow.
## API is identical to PRO — upgrade is drop-in (just swap the addon folder).
extends Node

class_name HealthSystem

# Emitted on any hp change
signal health_changed(handle: Dictionary, old_hp: float, new_hp: float)
signal died(handle: Dictionary)
signal shield_changed(handle: Dictionary, old_sh: float, new_sh: float)

const MAX_DAMAGE_TYPES := 4

var _units: Dictionary = {}
var _next_id: int = 0

## Create a health unit. Returns a handle Dictionary.
## owner: any Node (used for cleanup on tree_exited)
## max_hp: float
## max_shield: float (0 = no shield)
## resistances: Dictionary { "fire":0.5, "poison":0.0 } — up to 4 keys (Lite limit)
func create(owner: Node, max_hp: float, max_shield: float = 0.0,
			resistances: Dictionary = {}) -> Dictionary:
	assert(resistances.size() <= MAX_DAMAGE_TYPES,
		"HealthSystem Lite: max %d damage types. Upgrade to PRO for unlimited." % MAX_DAMAGE_TYPES)
	var id := _next_id
	_next_id += 1
	var handle := {
		"_id": id, "_owner": owner,
		"max_hp": max_hp, "hp": max_hp,
		"max_shield": max_shield, "shield": max_shield,
		"resistances": resistances.duplicate(),
		"alive": true
	}
	_units[id] = handle
	if owner and is_instance_valid(owner):
		owner.tree_exited.connect(func(): destroy(handle))
	return handle

## Apply damage. damage_type="" means untyped (no resistance).
func damage(handle: Dictionary, amount: float, damage_type: String = "") -> float:
	if not handle.get("alive", false):
		return 0.0
	var res: float = handle.resistances.get(damage_type, 0.0) if damage_type != "" else 0.0
	var effective := amount * (1.0 - clampf(res, 0.0, 1.0))
	var old_sh: float = handle.shield
	var old_hp: float = handle.hp
	# Shield absorbs first
	if handle.shield > 0.0:
		var sh_dmg := minf(handle.shield, effective)
		handle.shield -= sh_dmg
		effective -= sh_dmg
		if not is_equal_approx(handle.shield, old_sh):
			emit_signal("shield_changed", handle, old_sh, handle.shield)
	handle.hp = maxf(0.0, handle.hp - effective)
	if not is_equal_approx(handle.hp, old_hp):
		emit_signal("health_changed", handle, old_hp, handle.hp)
	if handle.hp <= 0.0 and handle.alive:
		handle.alive = false
		emit_signal("died", handle)
	return effective

## Heal hp (does not exceed max_hp).
func heal(handle: Dictionary, amount: float) -> void:
	if not handle.get("alive", false):
		return
	var old_hp: float = handle.hp
	handle.hp = minf(handle.max_hp, handle.hp + amount)
	if not is_equal_approx(handle.hp, old_hp):
		emit_signal("health_changed", handle, old_hp, handle.hp)

## Restore shield.
func restore_shield(handle: Dictionary, amount: float) -> void:
	var old_sh: float = handle.shield
	handle.shield = minf(handle.max_shield, handle.shield + amount)
	if not is_equal_approx(handle.shield, old_sh):
		emit_signal("shield_changed", handle, old_sh, handle.shield)

## Instantly kill.
func kill(handle: Dictionary) -> void:
	damage(handle, handle.hp + handle.shield + 1.0)

## Revive with optional hp amount (defaults to full).
func revive(handle: Dictionary, hp: float = -1.0) -> void:
	handle.alive = true
	var new_hp := handle.max_hp if hp < 0.0 else clampf(hp, 0.001, handle.max_hp)
	var old_hp: float = handle.hp
	handle.hp = new_hp
	emit_signal("health_changed", handle, old_hp, handle.hp)

func hp(handle: Dictionary) -> float: return handle.hp
func max_hp(handle: Dictionary) -> float: return handle.max_hp
func shield(handle: Dictionary) -> float: return handle.shield
func is_alive(handle: Dictionary) -> bool: return handle.get("alive", false)
func hp_ratio(handle: Dictionary) -> float:
	return handle.hp / handle.max_hp if handle.max_hp > 0.0 else 0.0

## Free the handle and disconnect signals.
func destroy(handle: Dictionary) -> void:
	_units.erase(handle.get("_id", -1))
	handle.clear()
