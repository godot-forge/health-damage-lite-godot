from PIL import Image, ImageDraw, ImageFont
import os, math

BASE   = os.path.dirname(os.path.abspath(__file__))
RED    = (220, 50, 50)
GREEN2 = (52, 211, 153)
BLUE   = (80, 140, 220)
DARK   = (24, 26, 38)
PANEL  = (33, 36, 52)
WHITE  = (235, 238, 245)
MUTED  = (140, 148, 168)
ORANGE = (230, 126, 34)

try:
    bf = ImageFont.truetype("C:/Windows/Fonts/segoeuib.ttf", 28)
    sf = ImageFont.truetype("C:/Windows/Fonts/segoeui.ttf", 16)
    cf = ImageFont.truetype("C:/Windows/Fonts/consola.ttf", 17)
    smf= ImageFont.truetype("C:/Windows/Fonts/segoeui.ttf", 13)
except:
    bf = sf = cf = smf = ImageFont.load_default()

def draw_health_bars(d, cx, cy, hp_ratio=0.7, shield_ratio=0.4):
    bar_w, bar_h = 200, 20
    # HP bar
    d.rectangle([cx - bar_w//2, cy - 30, cx + bar_w//2, cy - 10], fill=PANEL, outline=MUTED, width=1)
    fill_w = int(bar_w * hp_ratio)
    if fill_w > 0:
        d.rectangle([cx - bar_w//2, cy - 30, cx - bar_w//2 + fill_w, cy - 10], fill=RED)
    d.text((cx, cy - 20), f"HP  {int(hp_ratio*100)}%", font=smf, fill=WHITE, anchor="mm")
    # Shield bar
    d.rectangle([cx - bar_w//2, cy, cx + bar_w//2, cy + 16], fill=PANEL, outline=MUTED, width=1)
    fill_s = int(bar_w * shield_ratio)
    if fill_s > 0:
        d.rectangle([cx - bar_w//2, cy, cx - bar_w//2 + fill_s, cy + 16], fill=BLUE)
    d.text((cx, cy + 8), f"SH  {int(shield_ratio*100)}%", font=smf, fill=WHITE, anchor="mm")

# icon 128x128
img = Image.new("RGB", (128, 128), DARK)
d = ImageDraw.Draw(img)
d.rectangle([0, 0, 128, 4], fill=RED)
draw_health_bars(d, 64, 58, 0.65, 0.35)
img.save(os.path.join(BASE, "icon.png"))

# cover 630x500
img = Image.new("RGB", (630, 500), DARK)
d = ImageDraw.Draw(img)
d.rectangle([0, 0, 630, 5], fill=RED)
d.text((315, 38), "Health & Damage PRO", font=bf, fill=WHITE, anchor="mm")
d.text((315, 66), "for Godot 4", font=sf, fill=MUTED, anchor="mm")
draw_health_bars(d, 315, 240, 0.7, 0.45)
# badges
for i, txt in enumerate(["HP / Shield", "Armor Layers", "Status Effects", "Lifesteal"]):
    x = 80 + i * 120
    d.rounded_rectangle([x-48, 340, x+48, 366], radius=10, fill=PANEL, outline=RED, width=1)
    d.text((x, 353), txt, font=smf, fill=WHITE, anchor="mm")
d.text((315, 460), "godot-forge.itch.io/health-damage-godot", font=sf, fill=MUTED, anchor="mm")
img.save(os.path.join(BASE, "cover.png"))

# preview 1280x720
img = Image.new("RGB", (1280, 720), DARK)
d = ImageDraw.Draw(img)
d.rectangle([0, 0, 1280, 6], fill=RED)
d.text((640, 50), "Health & Damage PRO — GodotForge", font=bf, fill=WHITE, anchor="mm")
draw_health_bars(d, 320, 350, 0.55, 0.3)
d.rounded_rectangle([640, 120, 1240, 600], radius=12, fill=PANEL)
lines = [
    ("# create for any node:", MUTED),
    ('hp = HealthSystem.create(self, 100.0, 50.0)', (130, 220, 160)),
    ("", WHITE),
    ('# deal damage with type:', MUTED),
    ('HealthSystem.damage(hp, 30.0, "fire")', (130, 220, 160)),
    ("", WHITE),
    ('# status effects:', MUTED),
    ('HealthSystem.apply_status(hp, "dot",', (130, 220, 160)),
    ('  {duration:3.0, tick:1.0, amount:5.0})', (130, 220, 160)),
    ("", WHITE),
    ('HealthSystem.died.connect(on_death)', (130, 220, 160)),
]
y = 145
for text, col in lines:
    if text: d.text((660, y), text, font=cf, fill=col)
    y += 36
img.save(os.path.join(BASE, "preview.png"))
print("assets done")
