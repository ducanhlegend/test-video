#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""script_stats.py - do script ke chuyen (tieng Viet) theo dung luat cua goi nay.

Chi dung thu vien chuan cua Python. Khong cai dat, khong tai gi.

DUNG:
    python3 script_stats.py script.txt
    python3 script_stats.py script.txt --seconds 60
    python3 script_stats.py script.txt --rate 2.7 --max-switches 2
    python3 script_stats.py script.txt --check story      # kiem G1 (cau luat + cau ket)
    python3 script_stats.py script.txt --json

DINH DANG SCRIPT:
    - Dong bat dau bang '#' la ghi chu -> bo qua.
    - Moi doan mo bang mot marker tren dong: [A] [B] [C]
        [A] ngoi 1  /  [B] ngoi 3 gioi han  /  [C] ngoi 3 toan tri
    - Mot cau mot dong (tool van chiu duoc nhieu cau tren mot dong).

KIEM GI:
    so tu, thoi luong uoc tinh, chuoi ngoi ke, so lan chuyen ngoi,
    cau dai, "ro ri" ngoi 1 vao doan B/C, troi dai tu xung.
    So khop dai tu sau khi BO DAU, nen script viet khong dau van kiem duoc.

MA THOAT: 0 = dat, 1 = khong dat, 2 = loi su dung / khong doc duoc file.
"""
import sys, os, re, json, unicodedata

MODES = ("A", "B", "C")
MODE_NAME = {"A": "ngoi 1 (toi)", "B": "ngoi 3 gioi han", "C": "ngoi 3 toan tri"}

# tu xung ngoi 1 ro rang (khong lan voi ngoi 3)
SELF_P1 = {"tôi", "tớ", "tao", "chúng tôi", "chúng tao"}
# "mình" vua la tu xung vua la tu phan than ("thay minh trong guong") -> chi tinh khi dung dau cau
SELF_P1_INITIAL = {"mình"}
# tu chi ngoi 3 (de kiem doan B/C co chu the khong)
THIRD = {"nó", "hắn", "gã", "thị", "ả", "y", "cô", "cô ấy", "cô ta", "ông", "ông ấy",
         "bà", "bà ấy", "anh", "anh ấy", "chị", "chị ấy", "em", "em ấy", "họ", "chúng nó",
         "người", "người đó", "người ấy", "ai đó", "kẻ", "thằng", "chàng", "nàng",
         "cô bé", "cậu bé", "đứa", "đứa bé"}


def fold(s):
    """bo dau tieng Viet -> so khop duoc ca script khong dau"""
    s = unicodedata.normalize("NFD", s)
    s = "".join(c for c in s if unicodedata.category(c) != "Mn")
    return s.replace("đ", "d").replace("Đ", "D").lower()


SELF_P1_F = {fold(t) for t in SELF_P1}
SELF_P1_INITIAL_F = {fold(t) for t in SELF_P1_INITIAL}
THIRD_F = {fold(t) for t in THIRD}
SELF_DISPLAY = {fold(t): t for t in (SELF_P1 | SELF_P1_INITIAL)}

WORD_RE = re.compile(r"\w+(?:['\u2019-]\w+)*", re.UNICODE)
SENT_SPLIT = re.compile(r"(?<=[.!?\u2026])\s+")
MARKER_RE = re.compile(r"^\[([ABC])\]\s*(.*)$")

STOPWORDS = {"và", "của", "là", "có", "thì", "một", "những", "các", "đã", "đang", "sẽ",
             "trong", "ngoài", "trên", "dưới", "với", "cho", "khi", "mà", "nên", "vì",
             "như", "để", "tôi", "nó", "cô", "bà", "ông", "anh", "chị", "em", "họ"}


def die(msg, code=2):
    print("LOI: " + msg, file=sys.stderr)
    raise SystemExit(code)


def words(text):
    return WORD_RE.findall(text)


def split_sentences(text):
    out = []
    for part in SENT_SPLIT.split(text):
        part = part.strip()
        if part:
            out.append(part)
    return out


def load(path):
    """-> (paragraphs, warnings) ; paragraphs = [{'mode':..,'sentences':[..]}]"""
    try:
        with open(path, "r", encoding="utf-8-sig") as f:
            raw = f.read()
    except OSError as e:
        die("khong doc duoc file '%s' (%s)" % (path, e))
    warnings = []
    paras = []
    mode = None
    saw_marker = False
    for lineno, line in enumerate(raw.splitlines(), 1):
        s = line.strip()
        if not s or s.startswith("#"):
            continue
        m = MARKER_RE.match(s)
        body = s
        if m:
            saw_marker = True
            mode = m.group(1)
            body = m.group(2).strip()
            paras.append({"mode": mode, "sentences": [], "line": lineno})
        else:
            if not paras:
                paras.append({"mode": mode, "sentences": [], "line": lineno})
        if not body:
            continue
        for sent in split_sentences(body):
            paras[-1]["sentences"].append(sent)
    # bo doan rong
    paras = [p for p in paras if p["sentences"]]
    if not paras:
        die("file '%s' khong co noi dung nao (sau khi bo dong '#' va dong trong)" % path, 1)
    if not saw_marker:
        warnings.append("khong tim thay marker [A]/[B]/[C] - dang doan la toan bo la ngoi 1 [A]")
        for p in paras:
            p["mode"] = "A"
    for p in paras:
        if p["mode"] is None:
            p["mode"] = "A"
            warnings.append("doan o dong %d khong co marker - tinh la [A]" % p["line"])
    return paras, warnings


def mode_chain(paras):
    chain = []
    for p in paras:
        if not chain or chain[-1] != p["mode"]:
            chain.append(p["mode"])
    return chain


def check_modes(paras, chain, max_switch):
    """-> (fails, warns)"""
    fails, warns = [], []
    if chain[0] == "B":
        fails.append("mo dau bang [B] (ngoi 3 gioi han) - cam: nguoi xem chua biet ai dang ke, "
                     "va khong biet nhan vat nao de bam vao")
    sw = len(chain) - 1
    if sw > max_switch:
        fails.append("co %d lan chuyen ngoi (gioi han %d): %s" % (sw, max_switch, " -> ".join(chain)))
    if len(chain) >= 4:
        if chain[:4] in (["A", "B", "C", "A"], ["A", "C", "B", "A"]):
            fails.append("chuoi %s bi cam trong 60 giay (3 lan chuyen, nguoi xem mat diem bam)"
                         % " -> ".join(chain[:4]))
    # trinh tu quay lai ngoi da roi bo: chi duoc o doan cuoi
    last = len(paras) - 1
    for i, p in enumerate(paras):
        if i == 0:
            continue
        earlier = [j for j in range(i) if paras[j]["mode"] == p["mode"]]
        if not earlier:
            continue
        between = {paras[j]["mode"] for j in range(earlier[-1], i)}
        if len(between) >= 2 and i < last - 1:
            warns.append("quay lai %s o doan %d (chua phai doan cuoi) - luat: chi quay lai o cau ket"
                         % (p["mode"], i + 1))
    # doan B/C khong co chu the ngoi 3
    for i, p in enumerate(paras):
        if p["mode"] in ("B", "C"):
            txt = fold(" ".join(p["sentences"]))
            has3 = any(re.search(r"(?<!\w)" + re.escape(t) + r"(?!\w)", txt) for t in THIRD_F)
            cap = any(w[0].isupper() for s in p["sentences"] for w in words(s)[1:])
            if not has3 and not cap:
                warns.append("doan %d la %s nhung khong co chu the ngoi 3 nao - kiem lai" % (i + 1, p["mode"]))
    # do dai doan: doan 1 cau ma doi ngoi la kho hieu
    for i, p in enumerate(paras):
        if len(p["sentences"]) == 1 and len(paras) > 1 and i not in (len(paras) - 1,):
            warns.append("doan %d chi co 1 cau - cau noi khong du de nguoi xem doi diem bam" % (i + 1))
    return fails, warns


def check_pronouns(paras):
    """-> (fails, warns, mixed_count, drift_info)"""
    fails, warns = [], []
    mixed = []
    per_para_self = []
    for i, p in enumerate(paras):
        self_used = set()
        for s in p["sentences"]:
            low = fold(s)
            found = {t for t in SELF_P1_F if re.search(r"(?<!\w)" + re.escape(t) + r"(?!\w)", low)}
            if re.match(r"^m\w*nh\b", low):
                found |= SELF_P1_INITIAL_F
            if p["mode"] in ("B", "C") and found:
                mixed.append((i + 1, s))
            self_used |= found
        per_para_self.append(self_used)
    if mixed:
        for idx, s in mixed[:5]:
            fails.append("doan %d la ngoi 3 nhung co tu xung ngoi 1: \"%s\"" % (idx, s[:70]))
        if len(mixed) > 5:
            fails.append("... va %d cau nua cung loi nay" % (len(mixed) - 5))
    all_self = set().union(*per_para_self) if per_para_self else set()
    disp = lambda st: sorted(SELF_DISPLAY.get(t, t) for t in st)
    if len(all_self) > 1:
        warns.append("nguoi ke dung %d cach tu xung khac nhau (%s) - chon mot"
                     % (len(all_self), ", ".join(disp(all_self))))
    for i, s in enumerate(per_para_self):
        if len(s) > 1:
            warns.append("doan %d tron %d cach tu xung (%s) - trong mot doan chi dung mot"
                         % (i + 1, len(s), ", ".join(disp(s))))
    return fails, warns, len(mixed), disp(all_self)


def check_story(sentences):
    """G1: cau luat <= 12 tu, cau ket <= 14 tu, cau ket goi lai cau luat."""
    fails, warns = [], []
    first, last = sentences[0], sentences[-1]
    w1, wl = words(first), words(last)
    if len(w1) > 12:
        fails.append("cau mo dau %d tu (gioi han 12): \"%s\"" % (len(w1), first[:70]))
    if len(wl) > 14:
        fails.append("cau ket %d tu (gioi han 14): \"%s\"" % (len(wl), last[:70]))
    c1 = {w.lower() for w in w1 if w.lower() not in STOPWORDS and len(w) > 1}
    cl = {w.lower() for w in wl if w.lower() not in STOPWORDS and len(w) > 1}
    shared = c1 & cl
    if len(shared) < 2:
        warns.append("cau ket chi goi lai %d tu cua cau mo dau (%s) - can >= 2 de nguoi xem thay vong tron"
                     % (len(shared), ", ".join(sorted(shared)) or "khong co"))
    return fails, warns, len(w1), len(wl), sorted(shared)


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
        rate = float(opt("--rate", 2.7))
        max_switch = int(opt("--max-switches", 2))
        long_limit = int(opt("--long", 25))
    except ValueError:
        die("--seconds / --rate / --max-switches / --long phai la so")
    if rate <= 0:
        die("--rate phai > 0")
    as_json = "--json" in argv
    story_mode = opt("--check", "") == "story"

    paras, warns = load(path)
    sents = [s for p in paras for s in p["sentences"]]
    total_words = sum(len(words(s)) for s in sents)
    chain = mode_chain(paras)
    switches = len(chain) - 1
    lens = [len(words(s)) for s in sents]
    duration = total_words / rate
    delta = (duration - seconds) / seconds * 100.0

    fails, w = [], []
    w += warns
    mf, mw = check_modes(paras, chain, max_switch)
    fails += mf
    w += mw
    pf, pw, mixed_n, all_self = check_pronouns(paras)
    fails += pf
    w += pw
    long_sents = [(i + 1, n) for i, n in enumerate(lens) if n > long_limit]
    if long_sents:
        w.append("%d cau dai hon %d tu (cau %s)" %
                 (len(long_sents), long_limit, ", ".join("%d:%dt" % x for x in long_sents[:5])))
    if abs(delta) > 10:
        fails.append("thoi luong uoc tinh %.1f s lech %+.1f%% so voi dich %.0f s (gioi han 10%%) "
                     "- %s" % (duration, delta, seconds,
                               "cat bot" if delta > 0 else "viet them hoac doc cham lai"))
    elif abs(delta) > 5:
        w.append("thoi luong lech %+.1f%% - con trong nguong nhung nen chinh" % delta)

    story = None
    if story_mode:
        sf, sw_, w1, wl, shared = check_story(sents)
        fails += sf
        w += sw_
        story = {"first_words": w1, "last_words": wl, "shared": shared}

    if as_json:
        print(json.dumps({
            "file": path, "paragraphs": len(paras), "mode_chain": chain, "switches": switches,
            "words": total_words, "sentences": len(sents), "longest": max(lens),
            "duration_est": round(duration, 2), "target": seconds, "delta_pct": round(delta, 2),
            "mixed_sentences": mixed_n, "self_pronouns": list(all_self),
            "fails": fails, "warns": w, "story": story, "ok": not fails,
        }, ensure_ascii=False, indent=2))
        return 0 if not fails else 1

    print("file            : %s" % path)
    print("paragraphs      : %d" % len(paras))
    print("mode chain      : %s" % " -> ".join(chain))
    print("switches        : %d  (gioi han: %d)" % (switches, max_switch))
    print("words           : %d" % total_words)
    print("est. duration   : %.1f s @ %.1f tu/giay   (dich %.0f s, lech %+.1f%%)"
          % (duration, rate, seconds, delta))
    print("sentences       : %d  (dai nhat %d tu, trung binh %.1f)"
          % (len(sents), max(lens), total_words / float(len(sents))))
    print("long sentences  : %d   (> %d tu)" % (len(long_sents), long_limit))
    print("mixed sentences : %d   (cau o doan B/C co tu xung ngoi 1)" % mixed_n)
    print("self pronouns   : %s" % (", ".join(all_self) if all_self else "khong co"))
    if story:
        print("G1 cau mo dau   : %d tu (<= 12) %s" % (story["first_words"], "OK" if story["first_words"] <= 12 else "FAIL"))
        print("G1 cau ket      : %d tu (<= 14) %s" % (story["last_words"], "OK" if story["last_words"] <= 14 else "FAIL"))
        print("G1 vong tron    : goi lai %d tu (%s)" % (len(story["shared"]), ", ".join(story["shared"]) or "-"))
    print("")
    if fails:
        print("KET QUA: KHONG DAT (%d loi)" % len(fails))
        for f in fails:
            print("  [X] " + f)
    else:
        print("KET QUA: DAT")
    if w:
        print("CANH BAO (%d):" % len(w))
        for x in w:
            print("  [!] " + x)
    return 0 if not fails else 1


if __name__ == "__main__":
    try:
        sys.exit(main(sys.argv))
    except KeyboardInterrupt:
        sys.exit(130)
