"""Flag cuboids for review using a local VF point cloud and a snapshot CSV."""

import argparse
import csv
import json
import math
from pathlib import Path
import re
import sys

import numpy as np

FIELDS = "frame,id,class,x,y,z,l,w,h,yaw,occluded".split(",")
SIZES = {
    "Car": ((3.8, 5.3), (1.7, 2.1), (1.4, 2.1)),
    "Truck": ((2.0, 16.0), (1.5, 2.6), (0.8, 4.1)),
    "Bus": ((10.0, 18.5), (2.5, 3.1), (3.0, 3.5)),
    "Cyclist": ((1.6, 3.5), (0.5, 1.5), (1.4, 2.0)),
    "Pedestrian": ((0.3, 0.9), (0.3, 0.9), (0.9, 1.95)),
}


class Context:
    def __init__(self, points, boxes):
        self.points = points
        self.boxes = boxes

    def footprint(self, box):
        dx = self.points[:, 0] - box["x"]
        dy = self.points[:, 1] - box["y"]
        c, s = math.cos(box["yaw"]), math.sin(box["yaw"])
        return abs(c * dx + s * dy), abs(-s * dx + c * dy)

    def points_in_box(self, box):
        u, v = self.footprint(box)
        z = self.points[:, 2]
        return self.points[(u <= box["l"] / 2) & (v <= box["w"] / 2)
                           & (abs(z - box["z"]) <= box["h"] / 2)]

    def ground_z(self, box):
        u, v = self.footprint(box)
        l, w = box["l"] / 2, box["w"] / 2
        z = self.points[(u <= l + 4) & (v <= w + 4) & ((u > l) | (v > w)), 2]
        if len(z) < 12:
            return None
        ground = float(np.percentile(z, 5))
        if np.count_nonzero((z >= ground - 0.1) & (z <= ground + 0.15)) < 12:
            return None
        return ground

    def size_range(self, cls):
        return tuple((low * 0.85, high * 1.15) for low, high in SIZES[cls])

    def neighbors(self, box, radius):
        return [other for other in self.boxes if other["id"] != box["id"]
                and math.hypot(other["x"] - box["x"], other["y"] - box["y"]) <= radius]


def rule_day(box, ctx):
    ground = ctx.ground_z(box)
    bottom = box["z"] - box["h"] / 2
    return ["E2"] if ground is not None and abs(bottom - ground) > 0.3 else []


def rule_size(box, ctx):
    bounds = ctx.size_range(box["cls"])
    return ["E3"] if any(not low <= box[axis] <= high
                          for axis, (low, high) in zip(("l", "w", "h"), bounds)) else []


def rule_pts(box, ctx):
    # Few points are a reason to inspect E6, including when a real object is occluded.
    return ["E6"] if len(ctx.points_in_box(box)) < 5 else []


# ---- Luật nhóm Nhom99 (mỗi hàm trả về danh sách mã lỗi) ----

VEHICLES = {"Car", "Truck", "Bus"}


def _angle_diff(a, b, period=2 * math.pi):
    d = (a - b) % period
    return min(d, period - d)


def _bev_corners(b):
    c, s = math.cos(b["yaw"]), math.sin(b["yaw"])
    return [(b["x"] + c * u - s * v, b["y"] + s * u + c * v)
            for u, v in ((b["l"] / 2, b["w"] / 2), (-b["l"] / 2, b["w"] / 2),
                         (-b["l"] / 2, -b["w"] / 2), (b["l"] / 2, -b["w"] / 2))]


def _area(poly):
    return abs(sum(x1 * y2 - x2 * y1
                   for (x1, y1), (x2, y2) in zip(poly, poly[1:] + poly[:1]))) / 2


def _clip(subject, clipper):
    out = subject
    for (ax, ay), (bx, by) in zip(clipper, clipper[1:] + clipper[:1]):
        def inside(p):
            return (bx - ax) * (p[1] - ay) - (by - ay) * (p[0] - ax) >= 0
        src, out = out, []
        for p, q in zip(src, src[1:] + src[:1]):
            if inside(q):
                if not inside(p):
                    out.append(_cross(p, q, (ax, ay), (bx, by)))
                out.append(q)
            elif inside(p):
                out.append(_cross(p, q, (ax, ay), (bx, by)))
        if not out:
            return []
    return out


def _cross(p, q, a, b):
    dx, dy = q[0] - p[0], q[1] - p[1]
    ex, ey = b[0] - a[0], b[1] - a[1]
    t = ((a[0] - p[0]) * ey - (a[1] - p[1]) * ex) / (dx * ey - dy * ex)
    return p[0] + t * dx, p[1] + t * dy


def bev_iou(a, b):
    pa, pb = _bev_corners(a), _bev_corners(b)
    inter = _area(_clip(pa, pb)) if math.hypot(a["x"] - b["x"], a["y"] - b["y"]) < 20 else 0.0
    union = a["l"] * a["w"] + b["l"] * b["w"] - inter
    return inter / union if union > 0 else 0.0


def rule_nguoc_dau(box, ctx):
    """E1 [R-N99-01]: xe ngược đầu so với các xe CÙNG LÀN (≤ 15 m, lệch ngang ≤ 2,5 m theo trục hộp).

    Bản đầu so với mọi xe trong 15 m: trên pre-label, review nhóm xác nhận 12 cờ nhầm vì xe
    làn ngược chiều. Giới hạn cùng làn giữ 3/4 ca E1 đã xác nhận, 0 cờ nhầm đã biết.
    """
    if box["cls"] not in VEHICLES:
        return []
    c, s = math.cos(box["yaw"]), math.sin(box["yaw"])
    near = [o for o in ctx.neighbors(box, 15) if o["cls"] in VEHICLES
            and abs(-s * (o["x"] - box["x"]) + c * (o["y"] - box["y"])) <= 2.5]
    if not near:
        return []
    ref = near[0]["yaw"]
    if any(_angle_diff(o["yaw"], ref) > math.radians(30) for o in near):
        return []  # các xe lân cận không thống nhất hướng thì bỏ qua
    return ["E1"] if _angle_diff(box["yaw"], ref) > math.radians(150) else []


def rule_lech_truc(box, ctx):
    """E1 [R-N99-01]: trục dài của cụm điểm (PCA trên BEV) lệch > 30° so với trục hộp."""
    if box["cls"] not in VEHICLES:
        return []
    pts = ctx.points_in_box(box)
    ground = ctx.ground_z(box)
    if ground is not None:
        pts = pts[pts[:, 2] > ground + 0.3]
    if len(pts) < 40:
        return []
    xy = pts[:, :2] - pts[:, :2].mean(axis=0)
    vals, vecs = np.linalg.eigh(np.cov(xy.T))
    if vals[1] < 2.5 * max(vals[0], 1e-6):
        return []  # cụm điểm không đủ dài để biết trục
    axis = math.atan2(vecs[1, 1], vecs[0, 1])
    return ["E1"] if _angle_diff(axis, box["yaw"], math.pi) > math.radians(30) else []


def rule_tran_diem(box, ctx):
    """E7 [R-N99-08]: nhiều điểm của vật nằm ngay ngoài hộp (hộp lệch tâm hoặc quá nhỏ)."""
    inside = ctx.points_in_box(box)
    if len(inside) < 15:
        return []
    ground = ctx.ground_z(box)
    floor = (ground if ground is not None else box["z"] - box["h"] / 2) + 0.3
    grown = dict(box, l=box["l"] + 1.0, w=box["w"] + 1.0)
    ring = ctx.points_in_box(grown)
    ring = ring[ring[:, 2] > floor]
    spill = len(ring) - len(inside[inside[:, 2] > floor])
    return ["E7"] if spill > 0.3 * len(inside) else []


def rule_trung(box, ctx):
    """E6: hai hộp chồng nhau với BEV-IoU > 0,3 thì có một hộp trùng."""
    return ["E6"] if any(bev_iou(box, o) > 0.3 for o in ctx.neighbors(box, 10)) else []


def rule_lop(box, ctx):
    """E4 [R-N99-05]: kích thước mâu thuẫn với lớp đã chọn."""
    l, h = box["l"], box["h"]
    if box["cls"] == "Car" and (l > 5.6 or h > 2.4):
        return ["E4"]
    if box["cls"] == "Truck" and l >= 9.0 and h >= 2.8 and box["w"] >= 2.5:
        return ["E4"]
    if box["cls"] == "Pedestrian" and max(l, box["w"]) > 1.2:
        return ["E4"]
    return []


def load_snapshot(path):
    boxes = {}
    seen = set()
    with path.open(newline="", encoding="utf-8-sig") as handle:
        reader = csv.DictReader(handle)
        if not set(FIELDS) <= set(reader.fieldnames or ()):
            raise ValueError(f"{path}: thiếu cột snapshot")
        for row in reader:
            f, ident = row["frame"], row["id"]
            key = f, ident
            box = {k: float(row[k]) for k in ("x", "y", "z", "l", "w", "h", "yaw")}
            if (key in seen or not ident or row["class"] not in SIZES
                    or not all(map(math.isfinite, box.values()))
                    or min(box["l"], box["w"], box["h"]) <= 0
                    or row["occluded"] not in {"0", "1"}):
                raise ValueError(f"{path}:{reader.line_num}: hộp không hợp lệ hoặc trùng ID")
            seen.add(key)
            if math.hypot(box["x"], box["y"]) <= 50:
                boxes.setdefault(f, []).append(dict(box, frame=f, id=ident, cls=row["class"],
                                                    occluded=row["occluded"] == "1"))
    return boxes


def load_points(data_dir, frame):
    match = re.fullmatch(r"s(\d{2})f(\d{2})", frame)
    if match is None:
        raise ValueError(f"Frame không hợp lệ: {frame}")
    seq, idx = match.groups()
    files = sorted((data_dir / f"sequence_{seq}" / "lidar").glob("*.bin"))
    if int(idx) >= len(files):
        raise ValueError(f"Không tìm thấy BIN VF cho {frame}")
    path = files[int(idx)]
    if not path.stat().st_size or path.stat().st_size % 16:
        raise ValueError(f"{path}: kích thước BIN không hợp lệ")
    return np.fromfile(path, dtype="<f4").reshape(-1, 4)


def compare_flags(flags, boxes, audit):
    """Quick check on one snapshot. Only meaningful when the audit errors still exist in it;
    on a K2 snapshot they were already fixed, so recall would be near zero by construction."""
    comparable = {(box["frame"], box["id"]) for frame in boxes.values() for box in frame}
    with audit.open(newline="", encoding="utf-8-sig") as handle:
        rows = csv.DictReader(handle)
        if not {"frame", "box_id", "ma_loi"} <= set(rows.fieldnames or ()):
            raise ValueError("Nhật ký thiếu frame, box_id hoặc ma_loi")
        keys = {(r["frame"], r["box_id"], r["ma_loi"]) for r in rows if r["ma_loi"]}
    observed = {key for key in keys if key[:2] in comparable}
    raised = {(f, ident, code) for f, ident, code, _ in flags}
    hits = len(observed & raised)
    return {"khop": hits, "audit_so_duoc": len(observed), "audit_ngoai_mau": len(keys - observed),
            "co_duy_nhat": len(raised), "recall": hits / len(observed) if observed else None,
            "precision": hits / len(raised) if raised else None}


def write_flags(handle, flags):
    writer = csv.writer(handle, lineterminator="\n")
    writer.writerow(("frame", "box_id", "ma_loi", "luat"))
    writer.writerows(flags)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("snapshot", type=Path)
    parser.add_argument("--data-vf", type=Path, required=True)
    parser.add_argument("--audit", type=Path,
                        help="Chỉ để thử nhanh trên MỘT snapshot chưa sửa. Recall/precision cho báo cáo: "
                             "dùng scripts/script_eval.py (chạy trên snapshot T và K1, không phải K2)")
    parser.add_argument("--out", type=Path, help="Ghi cờ CSV UTF-8 trực tiếp vào tệp")
    args = parser.parse_args()
    rules = [(f"R_{name[5:].upper()}", rule) for name, rule in globals().items()
             if name.startswith("rule_") and callable(rule)]
    try:
        boxes = load_snapshot(args.snapshot)
        flags = []
        for frame, rows in boxes.items():
            ctx = Context(load_points(args.data_vf, frame), rows)
            for box in rows:
                for label, rule in rules:
                    flags.extend((frame, box["id"], code, label) for code in rule(box, ctx))
        summary = {"cuboid": sum(map(len, boxes.values())), "co": len(flags)}
        if args.audit:
            summary.update(compare_flags(flags, boxes, args.audit))
    except (OSError, ValueError) as exc:
        parser.exit(2, f"{exc}\n")
    if args.out:
        with args.out.open("w", encoding="utf-8", newline="") as handle:
            write_flags(handle, flags)
    else:
        write_flags(sys.stdout, flags)
    print(json.dumps(summary, ensure_ascii=False), file=sys.stderr)


if __name__ == "__main__":
    main()
