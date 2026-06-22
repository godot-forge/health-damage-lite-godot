# Health & Damage System Lite — Godot 4

Drop-in health, shield and damage for any node. Zero boilerplate.

## Features (Lite — Free)
- HP + Shield in one handle
- Typed damage with resistances (up to 4 types)
- Signals: `health_changed`, `died`, `shield_changed`
- Revive / Kill helpers
- Handle-based — attach to any Node, auto-cleanup on tree_exit

## Upgrade to PRO ($5.99)
- Unlimited damage types
- Armor layers (flat absorption per type)
- Status effects: DOT, regen, stun, slow
- Lifesteal
- Damage history log
- `update(delta)` for tick-based effects

👉 [Get PRO on itch.io](https://godot-forge.itch.io/health-damage-godot)

## Quick Start

```gdscript
# Enable plugin → HealthSystem autoloaded

var hp = HealthSystem.create(self, 100.0, 50.0)
HealthSystem.health_changed.connect(func(h, old, new): update_bar(new))
HealthSystem.died.connect(func(h): play_death())

HealthSystem.damage(hp, 30.0, "fire")
HealthSystem.heal(hp, 10.0)
```

## License
MIT — free to use in any project, commercial or personal.
