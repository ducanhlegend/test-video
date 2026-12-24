#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""shotlist_check.py - kiem shot list (CSV) cua short hoat hinh 45-90 giay.

Chi dung thu vien chuan cua Python.

DUNG:
    python3 shotlist_check.py shotlist.csv
    python3 shotlist_check.py shotlist.csv --seconds 60 --max-static 15
    python3 shotlist_check.py shotlist.csv --json

COT BAT BUOC (dung ten, thu tu tuy y):
    shot, beat, start, dur, size, angle, motion, caption, why

    beat     : 1..9  (9 nhip trong references/01_TRUYEN.md)
    start    : giay bat dau (so)
    dur      : do dai canh (giay)
    size     : WS FS MS CU ECU OTS POV
    angle    : front left right back side low high
    motion   : push parallax drift rack static
    caption  : chu tren khung (<= 3 tu)
    why      : canh nay lam gi cho truyen (KHONG duoc de trong)

KIEM GI:
    du 9 nhip / why trong / ty le canh dung yen <= 15% / caption <= 3 tu /
    khong 2 canh lien tiep cung co + cung huong / tong thoi luong so voi dich /
    do dai canh trung binh 2.5-4.0 s / timeline co bi chong hay ho khong.

MA THOAT: 0 = dat, 1 = khong dat, 2 = loi su dung / khong doc duoc file.
"""
import sys, os, csv, json

REQUIRED = ["shot", "beat", "start", "dur", "size", "angle", "motion", "caption", "why"]
SIZES = {"WS", "FS", "MS", "CU", "ECU", "OTS", "POV"}
ANGLES = {"front", "left", "right", "back", "side", "low", "high"}
MOTIONS = {"push", "parallax", "drift", "rack", "static"}
BEATS = {str(i) for i in range(1, 10)}
WORD_RE = __import__("re").compile(r"\w+(?:['\u2019-]\w+)*", __import__("re").UNICODE)


def die(msg, code=2):
    print("LOI: " + msg, file=sys.stderr)
    raise SystemExit(code)


def num(v, what, row):
    try:
        return float(str(v).strip().replace(",", "."))
    except (TypeError, ValueError):
        die("dong %s: cot '%s' khong phai so ('%s')" % (row, what, v))


def main(argv):
    if len(argv) < 2 or argv[1] in ("-h", "--help"):
        print(__doc__)
        return 0 if len(argv) > 1 else 2
    path = argv[1]
    if not os.path.exists(path):
        die("khong tim thay file '%s'" % path)

    def opt(name, default):
        if name in argv:
            i = argv.index(name)
            if i + 1 >= len(argv):
                die("thieu gia tri sau %s" % name)
            return argv[i + 1]
        for a in argv:
            if a.startswith(name + "="):
                return a.split("=", 1)[1]
        return default

    try:
        seconds = float(opt("--seconds", 60))
        max_static = float(opt("--max-static", 15))
    except ValueError:
        die("--seconds / --max-static phai la so")
    as_json = "--json" in argv

    try:
        with open(path, "r", encoding="utf-8-sig", newline="") as f:
            rows = list(csv.DictReader(f))
    except OSError as e:
        die("khong doc duoc file '%s' (%s)" % (path, e))
    except csv.Error as e:
        die("CSV hong: %s" % e)

    if not rows:
        print("LOI: file '%s' khong co dong du lieu nao (chi co header?)" % path, file=sys.stderr)
        print("KET QUA: KHONG DAT (0 canh)")
        return 1
    fieldnames = list(rows[0].keys())
    if fieldnames == [None] or None in fieldnames:
        die("CSV khong co header hop le - dong dau phai la ten cot: %s" % ",".join(REQUIRED))
    missing_cols = [c for c in REQUIRED if c not in fieldnames]
    if missing_cols:
        die("thieu cot: %s (can du: %s)" % (", ".join(missing_cols), ", ".join(REQUIRED)))

    fails, warns = [], []
    data = []
    for i, r in enumerate(rows, start=2):          # dong 1 = header
        if not any((v or "").strip() for v in r.values()):
            continue
        d = {k: (r.get(k) or "").strip() for k in REQUIRED}
        d["_row"] = i
        d["start_f"] = num(d["start"], "start", i)
        d["dur_f"] = num(d["dur"], "dur", i)
        d["beat_s"] = d["beat"]
        d["cap_n"] = len(WORD_RE.findall(d["caption"]))
        data.append(d)

    if not data:
        print("LOI: khong co dong du lieu nao doc duoc", file=sys.stderr)
        print("KET QUA: KHONG DAT (0 canh)")
        return 1

    n = len(data)
    # 9 nhip
    beats = sorted({d["beat_s"] for d in data}, key=lambda x: (len(x), x))
    bad_beats = [b for b in beats if b not in BEATS]
    missing_beats = sorted(BEATS - set(beats), key=int)
    if missing_beats:
        fails.append("thieu nhip: %s (can du 1..9)" % ", ".join(missing_beats))
    if bad_beats:
        fails.append("nhip khong hop le: %s (chi dung 1..9)" % ", ".join(bad_beats))

    # why
    no_why = [d["_row"] for d in data if not d["why"]]
    if no_why:
        fails.append("%d canh khong co 'why' (dong %s)" % (len(no_why), ", ".join(map(str, no_why[:8]))))

    # static
    statics = [d for d in data if d["motion"].lower() == "static"]
    pct = 100.0 * len(statics) / n
    if pct > max_static:
        fails.append("canh dung yen %.1f%% > %.0f%% (%d/%d) - dong: %s"
                     % (pct, max_static, len(statics), n, ", ".join(str(d["_row"]) for d in statics)))

    # caption
    long_cap = [(d["_row"], d["cap_n"], d["caption"]) for d in data if d["cap_n"] > 3]
    if long_cap:
        fails.append("%d caption dai hon 3 tu: %s" % (len(long_cap),
                     "; ".join("dong %d: '%s' (%d tu)" % (r, c, k) for r, k, c in long_cap[:5])))

    # 2 canh lien tiep cung co + cung huong
    dup = []
    for a, b in zip(data, data[1:]):
        if a["size"].upper() == b["size"].upper() and a["angle"].lower() == b["angle"].lower():
            dup.append((a["_row"], b["_row"], a["size"].upper(), a["angle"].lower()))
    if dup:
        fails.append("2 canh lien tiep cung co + cung huong: %s"
                     % "; ".join("dong %d-%d (%s/%s)" % x for x in dup[:5]))

    # gia tri la
    bad_size = sorted({d["size"].upper() for d in data} - SIZES)
    bad_angle = sorted({d["angle"].lower() for d in data} - ANGLES)
    bad_motion = sorted({d["motion"].lower() for d in data} - MOTIONS)
    if bad_size:
        warns.append("size la: %s (dung: %s)" % (", ".join(bad_size), " ".join(sorted(SIZES))))
    if bad_angle:
        warns.append("angle la: %s (dung: %s)" % (", ".join(bad_angle), " ".join(sorted(ANGLES))))
    if bad_motion:
        warns.append("motion la: %s (dung: %s)" % (", ".join(bad_motion), " ".join(sorted(MOTIONS))))

    # thoi luong
    total = sum(d["dur_f"] for d in data)
    avg = total / n
    dev = (total - seconds) / seconds * 100.0
    if abs(dev) > 10:
        fails.append("tong thoi luong %.1f s lech %+.1f%% so voi dich %.0f s (gioi han 10%%)"
                     % (total, dev, seconds))
    elif abs(dev) > 5:
        warns.append("tong thoi luong %.1f s lech %+.1f%% - chinh lai" % (total, dev))
    if not (2.5 <= avg <= 4.0):
        warns.append("do dai canh trung binh %.2f s ngoai khoang 2.5-4.0 s" % avg)

    # timeline: ho / chong
    order = sorted(data, key=lambda d: d["start_f"])
    for a, b in zip(order, order[1:]):
        gap = b["start_f"] - (a["start_f"] + a["dur_f"])
        if gap > 0.05:
            warns.append("ho %.2f s giua dong %d va %d" % (gap, a["_row"], b["_row"]))
        elif gap < -0.05:
            warns.append("chong %.2f s giua dong %d va %d" % (-gap, a["_row"], b["_row"]))
    end = order[-1]["start_f"] + order[-1]["dur_f"]
    if abs(end - seconds) > 0.5:
        warns.append("canh cuoi ket thuc o %.1f s (dich %.0f s)" % (end, seconds))

    result = {
        "file": path, "rows": n, "beats": beats, "missing_beats": missing_beats,
        "total": round(total, 2), "avg": round(avg, 2), "delta_pct": round(dev, 2),
        "static_pct": round(pct, 1), "fails": fails, "warns": warns, "ok": not fails,
    }
    if as_json:
        print(json.dumps(result, ensure_ascii=False, indent=2))
        return 0 if not fails else 1

    print("file            : %s" % path)
    print("rows            : %d" % n)
    print("beats covered   : %s%s" % (",".join(beats),
          "   (thieu: %s)" % ",".join(missing_beats) if missing_beats else "   (du 9)"))
    print("missing why     : %s" % ("none" if not no_why else ", ".join(map(str, no_why))))
    print("static shots    : %d / %d = %.1f%%      (gioi han %.0f%%)" % (len(statics), n, pct, max_static))
    print("avg shot length : %.2f s" % avg)
    print("total duration  : %.1f s  (dich %.0f s, lech %+.1f%%)" % (total, seconds, dev))
    print("captions > 3w   : %s" % ("none" if not long_cap else "%d" % len(long_cap)))
    print("duplicate size  : %s" % ("none" if not dup else
          "; ".join("rows %d-%d (%s/%s)" % x for x in dup)))
    print("")
    if fails:
        print("KET QUA: KHONG DAT (%d loi)" % len(fails))
        for f in fails:
            print("  [X] " + f)
    else:
        print("KET QUA: DAT")
    if warns:
        print("CANH BAO (%d):" % len(warns))
        for x in warns:
            print("  [!] " + x)
    return 0 if not fails else 1


if __name__ == "__main__":
    try:
        sys.exit(main(sys.argv))
    except KeyboardInterrupt:
        sys.exit(130)
