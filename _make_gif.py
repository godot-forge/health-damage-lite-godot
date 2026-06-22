from PIL import Image, ImageDraw, ImageFont
import os

BASE   = os.path.dirname(os.path.abspath(__file__))
RED    = (220, 50, 50)
GREEN2 = (52, 211, 153)
BLUE   = (80, 140, 220)
DARK   = (24, 26, 38)
PANEL  = (33, 36, 52)
WHITE  = (235, 238, 245)
MUTED  = (140, 148, 168)
ORANGE = (230, 126, 34)
CODE   = (130, 220, 160)
W, H   = 640, 400

try:
    title_f = ImageFont.truetype("C:/Windows/Fonts/segoeuib.ttf", 26)
    code_f  = ImageFont.truetype("C:/Windows/Fonts/consola.ttf", 17)
    badge_f = ImageFont.truetype("C:/Windows/Fonts/segoeui.ttf", 15)
    small_f = ImageFont.truetype("C:/Windows/Fonts/segoeui.ttf", 13)
except:
    title_f = code_f = badge_f = small_f = ImageFont.load_default()

STEPS = [
    {"badge": "❤️ Create HP + Shield in 1 line", "hp": 0.85, "sh": 0.6, "lines": [
        ("# any node gets a health unit:", MUTED),
        ('hp = HealthSystem.create(self, 100.0, 50.0)', CODE),
        ("", WHITE),
        ("# listen to signals:", MUTED),
        ('HealthSystem.health_changed.connect(on_hp)', CODE),
        ('HealthSystem.died.connect(on_death)', CODE),
    ]},
    {"badge": "🛡️ Armor + typed damage", "hp": 0.55, "sh": 0.0, "lines": [
        ("# fire damage hits 50% harder on ice res:", MUTED),
        ('HealthSystem.damage(hp, 40.0, "fire")', CODE),
        ("", WHITE),
        ("# armor absorbs flat damage before resist:", MUTED),
        ('hp = HealthSystem.create(self, 100, 0, {},', CODE),
        ('  [{absorb:20,"type":""}])', CODE),
    ]},
    {"badge": "☠️ Status effects — DOT, regen, stun", "hp": 0.3, "sh": 0.0, "lines": [
        ("# apply poison over time:", MUTED),
        ('HealthSystem.apply_status(hp, "dot", {', CODE),
        ('  duration:5.0, tick:1.0, amount:8.0})', CODE),
        ("", WHITE),
        ("# call update() in _process:", MUTED),
        ('HealthSystem.update(hp, delta)', CODE),
    ]},
    {"badge": "🩸 Lifesteal + history", "hp": 0.65, "sh": 0.25, "lines": [
        ("# attacker heals from damage dealt:", MUTED),
        ('hero = HealthSystem.create(self, 100, 0,', CODE),
        ('  {}, [], lifesteal=0.2)', CODE),
        ("", WHITE),
        ("# full damage log:", MUTED),
        ('var log = HealthSystem.history(hero)', CODE),
    ]},
]

def draw_bars(d, hp_r, sh_r):
    bx, by = 30, 280
    bw, bh = W - 60, 18
    # HP
    d.rectangle([bx, by, bx+bw, by+bh], fill=PANEL, outline=MUTED, width=1)
    fw = int(bw * max(0.0, hp_r))
    if fw > 0: d.rectangle([bx, by, bx+fw, by+bh], fill=RED)
    d.text((bx+6, by+9), f"HP  {int(hp_r*100)}%", font=small_f, fill=WHITE, anchor="lm")
    # Shield
    d.rectangle([bx, by+24, bx+bw, by+24+14], fill=PANEL, outline=MUTED, width=1)
    sw = int(bw * max(0.0, sh_r))
    if sw > 0: d.rectangle([bx, by+24, bx+sw, by+24+14], fill=BLUE)
    d.text((bx+6, by+24+7), f"SH  {int(sh_r*100)}%", font=small_f, fill=WHITE, anchor="lm")

def make_frame(step):
    img = Image.new("RGB", (W, H), DARK)
    d = ImageDraw.Draw(img)
    d.rectangle([0, 0, W, 4], fill=RED)
    d.text((20, 16), "Health & Damage PRO", font=title_f, fill=WHITE)
    d.text((20, 50), "for Godot 4", font=small_f, fill=MUTED)
    badge_txt = step["badge"]
    bw2 = int(d.textlength(badge_txt, font=badge_f)) + 24
    d.rounded_rectangle([20, 78, 20+bw2, 106], radius=13, fill=(44, 48, 68))
    d.rectangle([20, 78, 34, 106], fill=RED)
    d.rounded_rectangle([20, 78, 34, 106], radius=13, fill=RED)
    d.text((46, 92), badge_txt, font=badge_f, fill=WHITE, anchor="lm")
    d.rounded_rectangle([16, 118, W-16, 268], radius=10, fill=PANEL)
    y = 136
    for text, col in step["lines"]:
        if text: d.text((34, y), text, font=code_f, fill=col)
        y += 30
    draw_bars(d, step["hp"], step["sh"])
    d.text((20, H-14), "godot-forge.itch.io/health-damage-godot", font=small_f, fill=MUTED)
    return img

frames, durations = [], []
for step in STEPS:
    img = make_frame(step)
    for _ in range(14): frames.append(img); durations.append(120)
    for i in range(4):
        fade = Image.blend(img, Image.new("RGB", (W, H), DARK), (i+1)/5*0.5)
        frames.append(fade); durations.append(60)

out = os.path.join(BASE, "health_damage_demo.gif")
frames[0].save(out, save_all=True, append_images=frames[1:],
               loop=0, duration=durations, optimize=False)
print(f"wrote {out} ({len(frames)} frames)")
