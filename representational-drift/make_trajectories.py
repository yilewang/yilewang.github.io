"""
Make figures/trajectories.webp for the hidden backup slide "Neural representation trajectories":
the three day-by-day figures (in figure_sources/) on one white sheet, each under its own label.

    python3 make_trajectories.py
"""
from pathlib import Path

from PIL import Image, ImageDraw, ImageFont

HERE = Path(__file__).parent
SRC = HERE / "figure_sources"
BOLD = ImageFont.truetype("/usr/share/fonts/opentype/inter/Inter-SemiBold.otf", 58)
PLAIN = ImageFont.truetype("/usr/share/fonts/opentype/inter/Inter-Regular.otf", 58)
W, GAP, LABEL = 4000, 90, 100          # sheet width, gap between the two lower figures, room for a label


def labelled(draw, x, y, strong, rest):
    draw.text((x, y), strong, font=BOLD, fill="#000")
    draw.text((x + draw.textlength(strong, font=BOLD), y), rest, font=PLAIN, fill="#555")


def main():
    top = Image.open(SRC / "traj_gonzalez.webp").convert("RGB")
    left = Image.open(SRC / "traj_peyrache.webp").convert("RGB")
    right = Image.open(SRC / "traj_vaidya.webp").convert("RGB")
    top = top.resize((W, round(top.height * W / top.width)), Image.LANCZOS)
    half = (W - GAP) // 2
    left = left.resize((half, round(left.height * half / left.width)), Image.LANCZOS)
    right = right.resize((half, round(right.height * half / right.width)), Image.LANCZOS)
    sheet = Image.new("RGB", (W, LABEL + top.height + 70 + LABEL + max(left.height, right.height)), "#fff")
    draw = ImageDraw.Draw(sheet)
    labelled(draw, 20, 14, "CA1, linear track", "   Gonzalez et al., 2019")
    sheet.paste(top, (0, LABEL))
    y = LABEL + top.height + 70
    labelled(draw, 20, y + 14, "Postsubiculum, head direction", "   Skromne Carrasco et al., 2026")
    labelled(draw, half + GAP + 20, y + 14, "CA1, treadmill belt", "   Vaidya et al., 2025")
    sheet.paste(left, (0, y + LABEL)); sheet.paste(right, (half + GAP, y + LABEL))
    sheet.save(HERE / "figures" / "trajectories.webp", quality=90, method=6)
    print("wrote figures/trajectories.webp", sheet.size)


if __name__ == "__main__":
    main()
