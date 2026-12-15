#!/usr/bin/env python3
"""Kiểm nhãn trước khi đóng job: lệch frame, lật hướng, trôi kích thước, gãy quỹ đạo.

Chỉ dùng labels.csv, ego.json và bev_points.json, KHÔNG dùng dự đoán v1/v2, nên cảnh báo không
kéo nhãn về phía mô hình. Màn hình chỉ in số đếm; chi tiết từng track ghi vào
ket-qua/canh_bao.csv (đã bị .gitignore chặn, không commit).

  python src/tinh-nang/kiem_truoc_khi_dong_job.py             quét 5 sequence
  python src/tinh-nang/kiem_truoc_khi_dong_job.py --tu-kiem   cấy lệch frame giả, đo tỉ lệ bắt được
"""
import base64
import csv
import json
import math
from pathlib import Path
import sys
import time

import numpy as np

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT))
from evalkit.core import SEQS, _track_rows, find_pack, load_seq, wrap  # noqa: E402

SYNC_RATIO = 1.15   # điểm trong hộp ở frame kề phải hơn frame hiện tại ít nhất 15%
SYNC_RUN = 3        # và kéo dài từ 3 frame liền nhau
SYNC_MIN_BOX = 3    # frame cần ít nhất 3 hộp có điểm
YAW_DEG = 90.0      # hướng lệch quá 90° so với hướng chung của track
SIZE_RATIO = 1.3    # cùng ngưỡng với episode size của evalkit
MOVE_M = 1.5        # đi từ 1,5 m mỗi frame trở lên mới tin hướng chạy
KINK_M = 4.0        # tâm hộp lệch quá 4 m so với ngoại suy vận tốc đều


def clouds(pack, seq):
    d = json.loads((pack / seq / "bev_points.json").read_text(encoding="utf-8"))
    return [np.frombuffer(base64.b64decode(f), dtype="<i2").reshape(-1, 2) * d["scale_m"] for f in d["frames"]]


def inside(pts, b):
    """Số điểm BEV nằm trong hộp b."""
    d = pts - b[:2]
    c, s = math.cos(b[6]), math.sin(b[6])
    return int(((np.abs(d[:, 0] * c + d[:, 1] * s) <= b[3] / 2) & (np.abs(d[:, 1] * c - d[:, 0] * s) <= b[4] / 2)).sum())


def support(q, pts):
    """S[i, g]: mỗi hộp nhãn của frame i chứa bao nhiêu điểm của đám mây frame g, với |i - g| <= 2.

    Lấy căn bậc hai để một xe gần nhiều điểm không lấn át cả frame.
    """
    L, n = q["labels"], q["n_frames"]
    return {(i, g): np.sqrt([inside(pts[g], b) for b in L["box"][L["frame"] == i]])
            for i in range(n) for g in range(max(0, i - 2), min(n, i + 3))}


def check_sync(S, src):
    """Đoạn frame mà cả bộ hộp nhãn khớp đám mây điểm của frame kề hơn frame của chính nó.

    src[f] là frame gốc của bộ nhãn đang gắn cho frame f (bình thường src[f] = f; --tu-kiem đổi để cấy lỗi).
    """
    n = len(src)
    shift = np.zeros(n, int)
    for f, i in enumerate(src):
        c = [S.get((i, g), np.zeros(len(S[i, i]))) if 0 <= g < n else np.zeros(len(S[i, i])) for g in (f, f - 1, f + 1)]
        if (np.max(c, 0) > 0).sum() < SYNC_MIN_BOX:
            continue
        now, prev, nxt = (x.sum() for x in c)
        if max(prev, nxt) > SYNC_RATIO * now:
            shift[f] = -1 if prev > nxt else 1
    out, f = [], 0
    while f < n:
        g = f
        while g < n and shift[g] == shift[f]:
            g += 1
        if shift[f] and g - f >= SYNC_RUN:
            out.append(("lech_frame", "", f, g - 1, f"khớp đám mây frame {int(shift[f]):+d}"))
        f = g
    return out


def to_frame(q, box, fa, fb):
    """(x, y, yaw) của hộp ở frame fa đưa sang hệ xe frame fb; None nếu qua khoảng đứt."""
    p, yaw = np.array([box[0], box[1], 1.0]), box[6]
    for f in range(fa + 1, fb + 1):
        T = q["ego"][f]
        if T is None:
            return None
        p, yaw = T @ p, yaw + math.atan2(T[1, 0], T[0, 0])
    return p[0], p[1], yaw


def turn(a, b):
    """Góc lệch tuyệt đối (độ) giữa hai hướng."""
    return abs(math.degrees(float(wrap(a - b))))


def check_tracks(q):
    """Sức khỏe từng track: hướng, kích thước, quỹ đạo (đã bù chuyển động xe thu)."""
    L, out = q["labels"], []
    for tid, rows in _track_rows(L).items():
        fr = [int(L["frame"][r]) for r in rows]
        box = L["box"][rows]
        size = box[:, 3:6].max(0) / np.maximum(box[:, 3:6].min(0), 1e-3)
        if size.max() > SIZE_RATIO:
            out.append(("troi_kich_thuoc", tid, fr[0], fr[-1], f"tỉ lệ lớn nhất/nhỏ nhất {size.max():.2f}"))
        # hướng: chia track thành hai phía mỗi lần lật, rồi lấy hướng chạy làm chuẩn để biết phía nào sai.
        # Track đứng yên không có hướng chạy thì đành coi phía thiểu số là phía bị lật.
        seg, side, against = [[0]], [0], [0] * len(rows)
        for k in range(1, len(rows)):
            t = to_frame(q, box[k - 1], fr[k - 1], fr[k])
            if t is None:
                seg.append([k])
                side.append(0)
                continue
            side.append(side[-1] ^ (turn(box[k][6], t[2]) > YAW_DEG))
            seg[-1].append(k)
            dx, dy = box[k][0] - t[0], box[k][1] - t[1]
            if math.hypot(dx, dy) / (fr[k] - fr[k - 1]) >= MOVE_M:
                run_dir = math.atan2(dy, dx)
                for i, yaw in ((k - 1, t[2]), (k, box[k][6])):
                    against[i] += 1 if turn(yaw, run_dir) > YAW_DEG else -1
        for s in seg:
            # phiếu dương: phía 0 ngược hướng chạy; phiếu âm: phía 1 ngược hướng chạy
            vote = sum(against[k] * (-1 if side[k] else 1) for k in s)
            if vote:
                bad, why = [k for k in s if side[k] == (vote < 0)], "ngược hướng chạy"
            else:
                one = [k for k in s if side[k]]
                bad = one if 2 * len(one) <= len(s) else [k for k in s if not side[k]]
                why = "ngược phần lớn track (track đứng yên)"
            kind = "lat_huong" if len({side[k] for k in s}) > 1 else "nguoc_ca_track"
            out += [(kind, tid, fr[k], fr[k], why) for k in bad]
        for k in range(2, len(rows)):
            a, b = to_frame(q, box[k - 2], fr[k - 2], fr[k]), to_frame(q, box[k - 1], fr[k - 1], fr[k])
            if a is None or b is None:
                continue
            w = (fr[k] - fr[k - 1]) / (fr[k - 1] - fr[k - 2])
            d = math.hypot(box[k][0] - b[0] - (b[0] - a[0]) * w, box[k][1] - b[1] - (b[1] - a[1]) * w)
            if d > KINK_M:
                out.append(("gay_quy_dao", tid, fr[k], fr[k], f"lệch {d:.1f} m so với ngoại suy"))
    return out


def run(pack=None):
    pack = find_pack(pack)
    rows = []
    for s in SEQS:
        q = load_seq(s, pack)
        rows += [(s, *r) for r in check_sync(support(q, clouds(pack, s)), range(q["n_frames"])) + check_tracks(q)]
    return rows


def self_test(pack=None):
    """Cấy lệch ±1 frame vào từng đoạn 3, 5, 9 frame rồi đếm số đoạn bị bắt."""
    pack = find_pack(pack)
    S = {s: support(q, clouds(pack, s)) for s in SEQS for q in [load_seq(s, pack)]}
    print("Cấy lệch 1 frame trong bộ nhớ, trượt từng frame; bỏ các cửa sổ chạm đoạn đã lệch sẵn.")
    for size in (3, 5, 9):
        hit = cover = total = 0
        for s in SEQS:
            n = max(i for i, _ in S[s]) + 1
            real = {f for r in check_sync(S[s], range(n)) for f in range(r[2] - 1, r[3] + 2)}
            for d in (-1, 1):
                for a in range(1, n - size):
                    win = set(range(a, a + size))
                    if win & real:
                        continue
                    src = [f + d if f in win else f for f in range(n)]
                    got = {f for r in check_sync(S[s], src) for f in range(r[2], r[3] + 1)} & win
                    hit, cover, total = hit + bool(got), cover + len(got), total + 1
        print(f"đoạn {size} frame: bắt được {hit}/{total} ({100 * hit / total:.1f}%), "
              f"phủ {cover}/{size * total} frame ({100 * cover / size / total:.1f}%)")


def main():
    sys.stdout.reconfigure(encoding="utf-8")
    if "--tu-kiem" in sys.argv:
        return self_test()
    t0 = time.perf_counter()
    rows = run()
    out = ROOT / "ket-qua/canh_bao.csv"
    with open(out, "w", newline="", encoding="utf-8-sig") as f:
        w = csv.writer(f)
        w.writerow(("seq", "loai", "track", "tu_frame", "den_frame", "chi_tiet"))
        w.writerows(rows)
    kinds = ("lech_frame", "lat_huong", "nguoc_ca_track", "troi_kich_thuoc", "gay_quy_dao")
    print(f"{'sequence':12}" + "".join(f"{k:>17}" for k in kinds))
    for s in (*SEQS, "GỘP"):
        print(f"{s:12}" + "".join(f"{sum(r[1] == k and s in (r[0], 'GỘP') for r in rows):>17}" for k in kinds))
    for s, k, _, a, b, why in rows:
        if k == "lech_frame":
            print(f"CHẶN ĐÓNG JOB: {s} frame {a}–{b}, nhãn {why}")
    print(f"{len(rows)} cảnh báo trong {time.perf_counter() - t0:.1f} giây; chi tiết ở {out.relative_to(ROOT).as_posix()}")


if __name__ == "__main__":
    main()
