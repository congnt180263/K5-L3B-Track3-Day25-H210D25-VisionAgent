"""Hình học box & thống kê. Hệ chuẩn duy nhất: [xmin, ymin, xmax, ymax] trong 0–1000."""
from __future__ import annotations

import math

from .constants import ABSTAIN_REASONS, BOX_AREA_MAX, BOX_AREA_MIN, DECISIONS


def iou(box_a, box_b) -> float:
    """IoU của 2 box [xmin, ymin, xmax, ymax] (cùng hệ toạ độ).

    - Trả 0.0 nếu một trong hai box là None / rỗng / suy biến (diện tích 0).
    - Kết quả nằm trong [0, 1].
    """
    try:
        if box_a is None or box_b is None or len(box_a) != 4 or len(box_b) != 4:
            return 0.0
        ax1, ay1, ax2, ay2 = map(float, box_a)
        bx1, by1, bx2, by2 = map(float, box_b)
    except (TypeError, ValueError):
        return 0.0
    if ax2 <= ax1 or ay2 <= ay1 or bx2 <= bx1 or by2 <= by1:
        return 0.0
    iw = max(0.0, min(ax2, bx2) - max(ax1, bx1))
    ih = max(0.0, min(ay2, by2) - max(ay1, by1))
    inter = iw * ih
    union = (ax2 - ax1) * (ay2 - ay1) + (bx2 - bx1) * (by2 - by1) - inter
    if union <= 0 or not math.isfinite(union):
        return 0.0
    return max(0.0, min(1.0, inter / union))


def box_area_ratio(box) -> float:
    """Tỉ lệ diện tích box (0–1000) so với toàn ảnh."""
    x1, y1, x2, y2 = map(float, box)
    return max(0.0, x2 - x1) * max(0.0, y2 - y1) / 1_000_000.0


def box_errors(box) -> list[str]:
    """Danh sách lỗi của một box chuẩn 0–1000 (rỗng = hợp lệ).

    Quy tắc (theo đề, Bước 5 – quy tắc 2):
      * đúng 4 số (int/float, không phải bool, không NaN)
      * 0 <= xmin < xmax <= 1000 và 0 <= ymin < ymax <= 1000
      * BOX_AREA_MIN < area_ratio < BOX_AREA_MAX
    """
    if not isinstance(box, (list, tuple)):
        return [f"box phải là list/tuple, nhận {type(box).__name__}"]
    if len(box) != 4:
        return [f"box phải có đúng 4 số, nhận {len(box)}"]
    for v in box:
        if isinstance(v, bool) or not isinstance(v, (int, float)):
            return [f"toạ độ không phải số: {v!r}"]
        if not math.isfinite(v):
            return [f"toạ độ không hữu hạn: {v!r}"]
    errs: list[str] = []
    x1, y1, x2, y2 = box
    if not (0 <= x1 < x2 <= 1000):
        errs.append(f"cần 0 <= xmin < xmax <= 1000, nhận xmin={x1}, xmax={x2}")
    if not (0 <= y1 < y2 <= 1000):
        errs.append(f"cần 0 <= ymin < ymax <= 1000, nhận ymin={y1}, ymax={y2}")
    if not errs:
        ratio = box_area_ratio(box)
        if not (BOX_AREA_MIN < ratio < BOX_AREA_MAX):
            errs.append(f"tỉ lệ diện tích {ratio:.4f} ngoài khoảng ({BOX_AREA_MIN}, {BOX_AREA_MAX})")
    return errs


def prediction_errors(pred: dict) -> list[str]:
    """Kiểm tra schema + nhất quán abstain/box của 1 dòng prediction (rỗng = hợp lệ).

    Quy tắc 1: abstain == True  -> decision == "ABSTAIN", abstain_reason ∈ ABSTAIN_REASONS,
                                   box_norm1000 là None hoặc [].
    Quy tắc 2: abstain == False -> decision ∈ {APPROVE, REJECT}, abstain_reason là None,
                                   box_norm1000 hợp lệ theo box_errors().
    Cũng yêu cầu: image_id (str), category (str), latency_ms > 0, model_name (str).
    """
    if not isinstance(pred, dict):
        return ["prediction phải là dict"]
    errs: list[str] = []
    for key in ("image_id", "category", "model_name"):
        v = pred.get(key)
        if not isinstance(v, str) or not v.strip():
            errs.append(f"{key} phải là chuỗi không rỗng")
    lat = pred.get("latency_ms")
    if isinstance(lat, bool) or not isinstance(lat, (int, float)) or not math.isfinite(lat) or lat <= 0:
        errs.append(f"latency_ms phải là số > 0, nhận {lat!r}")

    abstain = pred.get("abstain")
    decision = pred.get("decision")
    reason = pred.get("abstain_reason")
    box = pred.get("box_norm1000")
    if not isinstance(abstain, bool):
        errs.append(f"abstain phải là bool, nhận {abstain!r}")
    elif abstain:
        if decision != "ABSTAIN":
            errs.append(f"abstain=true nhưng decision={decision!r} (phải là ABSTAIN)")
        if reason not in ABSTAIN_REASONS:
            errs.append(f"abstain_reason {reason!r} không thuộc {ABSTAIN_REASONS}")
        if box not in (None, []):
            errs.append("abstain=true nhưng box_norm1000 không rỗng")
    else:
        if decision not in DECISIONS or decision == "ABSTAIN":
            errs.append(f"abstain=false nhưng decision={decision!r} (phải là APPROVE/REJECT)")
        if reason is not None:
            errs.append(f"abstain=false nhưng abstain_reason={reason!r} (phải là null)")
        errs.extend(f"box_norm1000: {e}" for e in box_errors(box))
    return errs


def wilson_ci(k: int, n: int, z: float = 1.96) -> tuple[float, float]:
    """Khoảng tin cậy Wilson score cho tỉ lệ k/n. n == 0 -> (0.0, 1.0)."""
    if n <= 0:
        return (0.0, 1.0)
    p = k / n
    z2 = z * z
    denom = 1.0 + z2 / n
    center = (p + z2 / (2 * n)) / denom
    half = z * math.sqrt(p * (1 - p) / n + z2 / (4 * n * n)) / denom
    return (max(0.0, center - half), min(1.0, center + half))
