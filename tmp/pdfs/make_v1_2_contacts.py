from pathlib import Path

from PIL import Image, ImageDraw, ImageFont

ROOT = Path(__file__).resolve().parent
RENDER = ROOT / "v1_2_render_final"
OUT = ROOT / "v1_2_contacts_final"
OUT.mkdir(parents=True, exist_ok=True)

pages = sorted(RENDER.glob("page-*.png"), key=lambda p: int(p.stem.split("-")[-1]))
thumb_w, thumb_h = 500, 707
gap, label_h = 28, 36
cols, rows = 2, 2
sheet_w = gap + cols * (thumb_w + gap)
sheet_h = gap + rows * (thumb_h + label_h + gap)
font = ImageFont.truetype(r"C:\Windows\Fonts\arial.ttf", 22)

for start in range(0, len(pages), cols * rows):
    batch = pages[start : start + cols * rows]
    sheet = Image.new("RGB", (sheet_w, sheet_h), "#d9e0e6")
    draw = ImageDraw.Draw(sheet)
    for slot, path in enumerate(batch):
        page = Image.open(path).convert("RGB")
        page.thumbnail((thumb_w, thumb_h), Image.Resampling.LANCZOS)
        col, row = slot % cols, slot // cols
        x = gap + col * (thumb_w + gap)
        y = gap + row * (thumb_h + label_h + gap)
        sheet.paste(page, (x, y))
        page_no = int(path.stem.split("-")[-1])
        draw.text((x, y + thumb_h + 4), f"Page {page_no}", fill="#172733", font=font)
    sheet.save(OUT / f"contact-{start // (cols * rows) + 1}.png")

print(f"pages={len(pages)} contacts={(len(pages) + 3) // 4}")
