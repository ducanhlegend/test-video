#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""loudness.py - do do to (LUFS) va true peak (dBTP) cua file WAV, khong can cai gi.

Chuan: ITU-R BS.1770-4 (K-weighting, khoi 400 ms, chong 75 %, cong -70 LUFS tuyet doi,
cong tuong doi -10 LU) va true peak 4x oversampled.

DUNG:
    python3 loudness.py final.wav
    python3 loudness.py final.wav --target -14 --tp -1.0
    python3 loudness.py --selftest

DOC DUOC: WAV PCM 8/16/24/32-bit, mono hoac nhieu kenh (kenh trai/phai tinh trong so 1.0).
KHONG doc: mp3, m4a, aac, flac, wav nen. Chuyen sang WAV truoc bang app dung cua ban.

MA THOAT: 0 = dat dich, 1 = chua dat / file im lang / qua ngan, 2 = loi su dung / file hong.
Khong bao gio chia cho 0 hay crash tren file rong.
"""
import sys, os, math, wave, struct

BLOCK, OVERLAP, ABS_GATE, REL_GATE = 0.400, 0.75, -70.0, -10.0


# ------------------------------------------------------------------ BS.1770-4
def k_coeffs(fs):
    f0, G, Q = 1681.974450955533, 3.999843853973347, 0.7071752369554196
    K = math.tan(math.pi * f0 / fs); Vh = 10 ** (G / 20.0); Vb = Vh ** 0.4996667741545416
    a0 = 1 + K / Q + K * K
    b1 = [(Vh + Vb * K / Q + K * K) / a0, 2 * (K * K - Vh) / a0, (Vh - Vb * K / Q + K * K) / a0,
          2 * (K * K - 1) / a0, (1 - K / Q + K * K) / a0]
    f0, Q = 38.13547087602444, 0.5003270373238773
    K = math.tan(math.pi * f0 / fs); a0 = 1 + K / Q + K * K
    b2 = [1.0, -2.0, 1.0, 2 * (K * K - 1) / a0, (1 - K / Q + K * K) / a0]
    return b1, b2


def biquad(x, c):
    b0, b1, b2, a1, a2 = c
    y = [0.0] * len(x); x1 = x2 = y1 = y2 = 0.0
    for i, v in enumerate(x):
        o = b0 * v + b1 * x1 + b2 * x2 - a1 * y1 - a2 * y2
        x2 = x1; x1 = v; y2 = y1; y1 = o; y[i] = o
    return y


def integrated(channels, fs):
    """-> (LUFS, so khoi dung duoc, so khoi qua cong)"""
    c1, c2 = k_coeffs(fs)
    hop = max(1, int(round(fs * BLOCK * (1 - OVERLAP))))
    per_hop = []
    for ch in channels:
        y = biquad(biquad(ch, c1), c2)
        s = []
        for i in range(0, len(y) - hop + 1, hop):
            acc = 0.0
            for v in y[i:i + hop]:
                acc += v * v
            s.append(acc / hop)
        per_hop.append(s)
    if not per_hop or not per_hop[0]:
        return -math.inf, 0, 0
    nhop = min(len(s) for s in per_hop)
    k = 4                                    # 4 hop x 100 ms = 400 ms
    blocks = []
    for b in range(nhop - k + 1):
        z = sum(sum(s[b:b + k]) / k for s in per_hop) / len(per_hop)
        if z <= 0:
            continue
        blocks.append(-0.691 + 10 * math.log10(z))
    if not blocks:
        return -math.inf, 0, 0
    gated = [l for l in blocks if l > ABS_GATE]
    if not gated:
        return -math.inf, len(blocks), 0
    rel = sum(10 ** (l / 10) for l in gated) / len(gated)
    rel_gate = 10 * math.log10(rel) + REL_GATE
    final = [l for l in gated if l > rel_gate]
    if not final:
        return -math.inf, len(blocks), 0
    mean = sum(10 ** (l / 10) for l in final) / len(final)
    return 10 * math.log10(mean), len(blocks), len(final)


# ------------------------------------------------------------------ true peak
def _sinc_table(phases=4, taps=32):
    tabs = []
    for p in range(phases):
        d = p / phases
        c = []
        for k in range(taps):
            t = k - taps / 2 + 1 - d
            s = 1.0 if t == 0 else math.sin(math.pi * t) / (math.pi * t)
            w = 0.42 - 0.5 * math.cos(2 * math.pi * (k + 0.5) / taps) + 0.08 * math.cos(4 * math.pi * (k + 0.5) / taps)
            c.append(s * w)
        sm = sum(c)
        tabs.append([v / sm for v in c])
    return tabs


def true_peak(channels, phases=4, taps=32, max_candidates=40000):
    """Dinh (linear) + 4x noi suy quanh cac dinh -> true peak (bien do tuyen tinh 0..1)."""
    peak = 0.0
    for ch in channels:
        if ch:
            m = max(abs(v) for v in ch)
            if m > peak:
                peak = m
    if peak <= 0:
        return 0.0
    tabs = _sinc_table(phases, taps)
    half = taps // 2
    thr = peak * 0.5
    cands = []
    for ch in channels:
        n = len(ch)
        for i in range(1, n - 1):
            v = abs(ch[i])
            if v < thr:
                continue
            if v >= abs(ch[i - 1]) and v >= abs(ch[i + 1]):
                cands.append((v, ch, i))
    if len(cands) > max_candidates:                     # giu cac dinh to nhat
        cands.sort(key=lambda t: -t[0])
        cands = cands[:max_candidates]
    best = peak
    for _, ch, i in cands:
        n = len(ch); lo = i - half + 1
        for p in range(phases):
            c = tabs[p]; acc = 0.0
            for k in range(taps):
                j = lo + k
                if 0 <= j < n:
                    acc += ch[j] * c[k]
            a = abs(acc)
            if a > best:
                best = a
    return best


# ------------------------------------------------------------------ WAV
def read_wav(path):
    try:
        with wave.open(path, "rb") as w:
            nch, sw, fs, n = w.getnchannels(), w.getsampwidth(), w.getframerate(), w.getnframes()
            raw = w.readframes(n)
    except wave.Error as e:
        print("LOI: '%s' khong phai WAV PCM doc duoc (%s). "
              "Chuyen sang WAV truoc (app dung hoac: ffmpeg -i in.mp4 out.wav)." % (path, e),
              file=sys.stderr)
        raise SystemExit(2)
    except OSError as e:
        print("LOI: khong doc duoc '%s' (%s)" % (path, e), file=sys.stderr)
        raise SystemExit(2)
    if sw == 1:
        v = [(b - 128) / 128.0 for b in raw]
    elif sw == 2:
        v = [s / 32768.0 for s in struct.unpack("<%dh" % (len(raw) // 2), raw)]
    elif sw == 3:
        v = []
        for i in range(0, len(raw), 3):
            b = raw[i] | (raw[i + 1] << 8) | (raw[i + 2] << 16)
            if b & 0x800000:
                b -= 1 << 24
            v.append(b / 8388608.0)
    elif sw == 4:
        v = [s / 2147483648.0 for s in struct.unpack("<%di" % (len(raw) // 4), raw)]
    else:
        print("LOI: do sau mau %d byte khong ho tro (8/16/24/32-bit PCM)" % sw, file=sys.stderr)
        raise SystemExit(2)
    ch = [v[c::nch] for c in range(nch)]
    return ch, fs, nch, sw


def db(x):
    return 20 * math.log10(x) if x > 0 else -math.inf


def analyze(path, target=-14.0, tp_limit=-1.0, quiet=False):
    ch, fs, nch, sw = read_wav(path)
    n = len(ch[0]) if ch else 0
    if n == 0:
        return {"ok": False, "err": "file rong (0 mau)", "path": path}
    dur = n / float(fs)
    if dur < BLOCK:
        return {"ok": False, "err": "file qua ngan (%.3f s < 0.4 s) - khong do duoc LUFS" % dur,
                "path": path, "duration": dur}
    peak_lin = max((max(abs(v) for v in c) if c else 0.0) for c in ch)
    if peak_lin <= 0:
        return {"ok": False, "err": "file im lang hoan toan (moi mau = 0)", "path": path,
                "duration": dur, "channels": nch, "fs": fs}
    lufs, blocks, used = integrated(ch, fs)
    tp = true_peak(ch)
    tp_db = db(tp)
    gain = target - lufs
    gain_tp = tp_limit - tp_db
    safe_gain = min(gain, gain_tp)
    ok = (abs(lufs - target) <= 0.5) and (tp_db <= tp_limit + 1e-9)
    return {"ok": ok, "path": path, "duration": dur, "channels": nch, "fs": fs,
            "bits": sw * 8, "lufs": lufs, "tp": tp_db, "target": target, "tp_limit": tp_limit,
            "gain": gain, "safe_gain": safe_gain, "blocks": blocks, "used_blocks": used,
            "peak_dbfs": db(peak_lin)}


def report(r):
    if not r.get("ok") and r.get("err"):
        print("file            : %s" % r["path"])
        print("KET QUA: KHONG DO DUOC - %s" % r["err"])
        return 1
    print("file            : %s" % r["path"])
    print("dinh dang       : %.2f s, %d kenh, %d Hz, %d-bit" %
          (r["duration"], r["channels"], r["fs"], r["bits"]))
    print("sample peak     : %+.2f dBFS" % r["peak_dbfs"])
    print("integrated      : %+.2f LUFS   (dich %+.1f, khoi dung %d/%d)"
          % (r["lufs"], r["target"], r["used_blocks"], r["blocks"]))
    print("true peak       : %+.2f dBTP   (gioi han %+.1f)" % (r["tp"], r["tp_limit"]))
    print("lech so dich    : %+.2f LU" % (r["lufs"] - r["target"]))
    if abs(r["lufs"] - r["target"]) > 0.5 or r["tp"] > r["tp_limit"]:
        print("gain can ap     : %+.2f dB%s" % (r["gain"],
              "" if abs(r["gain"] - r["safe_gain"]) < 0.01 else
              "  (nhung chi nen %+.2f dB de giu true peak)" % r["safe_gain"]))
    print("")
    if r["ok"]:
        print("KET QUA: DAT  (%.1f LUFS / %+.1f dBTP)" % (r["lufs"], r["tp"]))
        return 0
    if abs(r["lufs"] - r["target"]) > 0.5:
        print("KET QUA: KHONG DAT - do to lech %.1f LU so voi dich" % (r["lufs"] - r["target"]))
    if r["tp"] > r["tp_limit"]:
        print("KET QUA: KHONG DAT - true peak %+.1f dBTP vuot %+.1f (se vo tieng khi ma hoa)" % (r["tp"], r["tp_limit"]))
    return 1


# ------------------------------------------------------------------ selftest
def selftest():
    import tempfile, wave as W
    tmp = tempfile.mkdtemp(prefix="loud_")
    ok = True

    def write(path, chans, fs, secs, bits=16):
        n = int(secs * fs)
        frames = bytearray()
        for i in range(n):
            for c in chans:
                v = max(-1.0, min(1.0, c(i, fs)))
                frames += struct.pack("<h", int(round(v * 32767)))
        with W.open(path, "wb") as w:
            w.setnchannels(len(chans)); w.setsampwidth(2); w.setframerate(fs); w.writeframes(bytes(frames))

    def sine(rms_db, freq=1000.0, phase=0.0):
        a = 10 ** (rms_db / 20.0) * math.sqrt(2)
        return lambda i, fs: a * math.sin(2 * math.pi * freq * i / fs + phase)

    def check(name, cond, detail=""):
        nonlocal ok
        print(("  [OK]   " if cond else "  [FAIL] ") + name + ("  " + detail if detail else ""))
        ok = ok and cond

    print("selftest loudness.py")
    # 1) sine 1 kHz, RMS -23 dBFS -> -23 LUFS (BS.1770 conformance)
    p1 = os.path.join(tmp, "s23.wav"); write(p1, [sine(-23.0)], 48000, 3.0)
    r1 = analyze(p1, -23.0, -1.0)
    check("sine 1 kHz RMS -23 dBFS -> -23 LUFS", abs(r1["lufs"] + 23.0) <= 0.15, "do duoc %+.2f" % r1["lufs"])
    # 2) stereo, -14
    p2 = os.path.join(tmp, "s14.wav"); write(p2, [sine(-14.0, 997.0, 0.0), sine(-14.0, 997.0, 0.7)], 44100, 3.0)
    r2 = analyze(p2, -14.0, -1.0)
    check("stereo 997 Hz, dich -14 LUFS", abs(r2["lufs"] + 14.0) <= 0.3, "do duoc %+.2f" % r2["lufs"])
    # 3) true peak cua sine bien do 0 dBFS
    p3 = os.path.join(tmp, "tp0.wav"); write(p3, [sine(-3.0103, 1000.0)], 48000, 2.0)
    r3 = analyze(p3, -14.0, -1.0)
    check("true peak sine 0 dBFS ~ 0 dBTP", abs(r3["tp"]) <= 0.3, "do duoc %+.2f" % r3["tp"])
    # 4) file 0.1 s
    p4 = os.path.join(tmp, "short.wav"); write(p4, [sine(-20.0)], 48000, 0.1)
    r4 = analyze(p4)
    check("file 0.1 s -> bao qua ngan, khong crash", (not r4["ok"]) and "qua ngan" in r4.get("err", ""),
          r4.get("err", ""))
    # 5) im lang
    p5 = os.path.join(tmp, "sil.wav"); write(p5, [lambda i, fs: 0.0], 48000, 2.0)
    r5 = analyze(p5)
    check("file im lang -> bao im lang, khong chia 0", (not r5["ok"]) and "im lang" in r5.get("err", ""),
          r5.get("err", ""))
    # 6) file hong
    p6 = os.path.join(tmp, "bad.wav")
    with open(p6, "wb") as f:
        f.write(b"not a wav at all")
    import io, contextlib
    err = io.StringIO()
    try:
        with contextlib.redirect_stderr(err):
            analyze(p6)
        check("file hong -> SystemExit", False)
    except SystemExit as e:
        check("file hong -> bao loi ro rang, exit 2", e.code == 2 and "khong phai WAV" in err.getvalue(),
              "exit %s" % e.code)
    # 7) 24-bit doc duoc
    p7 = os.path.join(tmp, "b24.wav")
    n = 24000; fr = bytearray()
    for i in range(n):
        q = int(math.sin(2 * math.pi * 997 * i / 48000) * 0.25 * 8388607)
        if q < 0: q += 1 << 24
        fr += bytes((q & 0xFF, (q >> 8) & 0xFF, (q >> 16) & 0xFF))
    with W.open(p7, "wb") as w:
        w.setnchannels(1); w.setsampwidth(3); w.setframerate(48000); w.writeframes(bytes(fr))
    r7 = analyze(p7)
    check("doc duoc WAV 24-bit", r7.get("bits") == 24 and math.isfinite(r7["lufs"]),
          "%+.2f LUFS" % r7["lufs"])

    for f in os.listdir(tmp):
        try:
            os.remove(os.path.join(tmp, f))
        except OSError:
            pass
    os.rmdir(tmp)
    print("")
    print("selftest: %s" % ("DAT" if ok else "KHONG DAT"))
    return 0 if ok else 1


def main(argv):
    if len(argv) >= 2 and argv[1] == "--selftest":
        return selftest()
    if len(argv) < 2 or argv[1] in ("-h", "--help"):
        print(__doc__)
        return 0 if len(argv) > 1 else 2
    path = argv[1]
    if not os.path.exists(path):
        print("LOI: khong tim thay file '%s'" % path, file=sys.stderr)
        return 2

    def opt(name, default):
        if name in argv:
            i = argv.index(name)
            if i + 1 >= len(argv):
                print("LOI: thieu gia tri sau %s" % name, file=sys.stderr)
                raise SystemExit(2)
            return argv[i + 1]
        for a in argv:
            if a.startswith(name + "="):
                return a.split("=", 1)[1]
        return default

    try:
        target = float(opt("--target", -14.0))
        tp = float(opt("--tp", -1.0))
    except ValueError:
        print("LOI: --target / --tp phai la so", file=sys.stderr)
        return 2
    return report(analyze(path, target, tp))


if __name__ == "__main__":
    try:
        sys.exit(main(sys.argv))
    except KeyboardInterrupt:
        sys.exit(130)
