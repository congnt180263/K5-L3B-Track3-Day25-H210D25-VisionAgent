"""Bước 6 — Visual overlay: Gold box (xanh lá) + Predicted box (đỏ)."""
from __future__ import annotations

from pathlib import Path

from PIL import Image, ImageDraw, ImageFont, ImageOps

GOLD_COLOR = (0, 200, 0)
PRED_COLOR = (230, 0, 0)


def norm1000_to_pixels(box, img_w: int, img_h: int) -> list[int]:
    """[xmin, ymin, xmax, ymax] 0–1000 -> pixel của ảnh kích thước (img_w, img_h)."""
    x1, y1, x2, y2 = box
    return [round(x1 * img_w / 1000), round(y1 * img_h / 1000),
            round(x2 * img_w / 1000), round(y2 * img_h / 1000)]


def draw_overlay(image_path, gold_box, pred_box, out_path, caption: str = "") -> Path:
    """Vẽ gold (xanh lá) và pred (đỏ) lên ảnh gốc, lưu PNG vào out_path.

    - gold_box / pred_box: box 0–1000 hoặc None (bỏ qua box None).
    - Độ dày nét tỉ lệ với kích thước ảnh (≥ 3 px), có nhãn "GOLD"/"PRED".
    - caption (tuỳ chọn) in ở góc trên trái trên nền đen.
    """
    with Image.open(image_path) as source:
        image = ImageOps.exif_transpose(source).convert("RGB")
    image.info.clear()

    width, height = image.size
    stroke = max(3, round(min(image.size) / 200))
    font_size = max(12, stroke * 4)
    font = ImageFont.load_default(size=font_size)
    draw = ImageDraw.Draw(image)

    gold_pixels = norm1000_to_pixels(gold_box, width, height) if gold_box else None
    pred_pixels = norm1000_to_pixels(pred_box, width, height) if pred_box else None
    for label, color, pixels in (("GOLD", GOLD_COLOR, gold_pixels), ("PRED", PRED_COLOR, pred_pixels)):
        if pixels is None:
            continue
        x1, y1, x2, y2 = pixels
        # Chừa viền xanh phía trong khi hai box trùng nhau.
        line_width = stroke * 2 if label == "GOLD" and gold_pixels == pred_pixels else stroke
        draw.rectangle((min(x1, width - 1), min(y1, height - 1),
                        min(x2, width - 1), min(y2, height - 1)),
                       outline=color, width=line_width)
        label_width = round(draw.textlength(label, font=font))
        x = min(x1, max(0, width - label_width - stroke))
        y = y1 - font_size - stroke if label == "GOLD" else y2 + stroke
        y = max(0, min(y, height - font_size))
        draw.text((x, y), label, font=font, fill=color, anchor="lt", stroke_width=1, stroke_fill="black")

    if caption:
        x = y = stroke
        left, top, right, bottom = draw.textbbox((x, y), caption, font=font, anchor="lt")
        draw.rectangle((left - stroke, top - stroke, right + stroke, bottom + stroke), fill="black")
        draw.text((x, y), caption, font=font, fill="white", anchor="lt")

    out_path = Path(out_path)
    out_path.parent.mkdir(parents=True, exist_ok=True)
    image.save(out_path, format="PNG")
    return out_path
