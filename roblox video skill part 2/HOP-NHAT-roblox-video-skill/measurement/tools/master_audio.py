"""Loudness + true peak, and a master step to a target (ITU-R BS.1770-4 / EBU R128).

usage:
  python master_audio.py <in.wav> <out.wav> [--target -14] [--tp -1.0] [--bits 16|24]
  python master_audio.py <in.wav> --report-only
  python master_audio.py --selftest

Why this file exists: the kit's rule is "master around -14 LUFS" (references/roblox/R6_VOICE_SOUND.md,
02_STORY_FORMULA.md), but no tool in the kit measured or enforced it. mix_audio.py normalises the voice to
-12 dBFS RMS, which lands near -11 LUFS, and a near-full-scale mix still reaches a TRUE peak above 0 dBFS
(measured: mix -11.2 LUFS, true peak +0.2 dBFS) where the encoder clips. This tool is the missing master stage.

No dependencies beyond the Python standard library: WAV in, WAV out. If numpy/imageio-ffmpeg happen to be
installed, an MP3 (or any ffmpeg-readable) INPUT is accepted too; otherwise convert to WAV first.
Nothing is installed and nothing is downloaded by this file.

What it measures:
  * integrated loudness  = BS.1770-4 (K-weighting, 400 ms blocks, 75 % overlap, -70 LUFS absolute gate,
                           -10 LU relative gate), reported as LUFS;
  * true peak            = 4x oversampled peak (windowed-sinc interpolation around the loud samples),
                           reported as dBTP. True peak is what encoders and DACs clip on; a sample peak of
                           -0.3 dBFS can still be +0.2 dBTP.

What it writes:
  * the mastered WAV (gain applied, rounded). If the gain that reaches the loudness target would push the
    true peak above --tp, the gain is reduced to respect --tp and the shortfall is printed: a quiet master is
    never a failure, a clipping master is.
"""
import sys, os, math, wave, struct, tempfile, shutil

# ---------------------------------------------------------------- BS.1770-4 K-weighting (any sample rate)
def k_coeffs(fs):
    # stage 1: high shelf, +4 dB, f0 = 1681.97 Hz, Q = 0.70718
    f0, G, Q = 1681.974450955533, 3.999843853973347, 0.7071752369554196
    K = math.tan(math.pi * f0 / fs); Vh = 10 ** (G / 20.0); Vb = Vh ** 0.4996667741545416
    a0 = 1 + K / Q + K * K
    b1 = [ (Vh + Vb * K / Q + K * K) / a0, 2 * (K * K - Vh) / a0, (Vh - Vb * K / Q + K * K) / a0,
           2 * (K * K - 1) / a0, (1 - K / Q + K * K) / a0 ]
    # stage 2: high pass, f0 = 38.1355 Hz, Q = 0.50033
    f0, Q = 38.13547087602444, 0.5003270373238773
    K = math.tan(math.pi * f0 / fs); a0 = 1 + K / Q + K * K
    b2 = [ 1.0, -2.0, 1.0, 2 * (K * K - 1) / a0, (1 - K / Q + K * K) / a0 ]
    return b1, b2

def biquad(x, c):
    """direct form 1, returns list (same length)"""
    b0, b1, b2, a1, a2 = c
    y = [0.0] * len(x); x1 = x2 = y1 = y2 = 0.0
    for i, v in enumerate(x):
        o = b0 * v + b1 * x1 + b2 * x2 - a1 * y1 - a2 * y2
        x2 = x1; x1 = v; y2 = y1; y1 = o; y[i] = o
    return y

# ---------------------------------------------------------------- true peak (4x oversampled, on candidates)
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
        sm = sum(c); tabs.append([v / sm for v in c])
    return tabs

def true_peak(channels, phases=4, taps=32):
    pk = max((max(abs(v) for v in ch) if ch else 0.0) for ch in channels)
    if pk <= 0: return 0.0
    tabs = _sinc_table(phases, taps); half = taps // 2; best = pk
    thr = pk * 0.4                      # interpolate only near the loud samples (fast, and 4 dB of margin)
    for ch in channels:
        n = len(ch)
        for i, v in enumerate(ch):
            if abs(v) < thr: continue
            lo = i - half + 1
            for p in range(phases):
                c = tabs[p]; acc = 0.0
                for k in range(taps):
                    j = lo + k
                    if 0 <= j < n: acc += ch[j] * c[k]
                if abs(acc) > best: best = abs(acc)
    return best

# ---------------------------------------------------------------- integrated loudness
BLOCK, OVERLAP, ABS_GATE, REL_GATE = 0.400, 0.75, -70.0, -10.0

def integrated(channels, fs, weights=None):
    """BS.1770-4 integrated loudness in LUFS, plus the gating statistics."""
    if weights is None:
        weights = [1.0] * len(channels)
    c1, c2 = k_coeffs(fs)
    hop = max(1, int(round(fs * BLOCK * (1 - OVERLAP))))      # 100 ms at 48 kHz
    per_hop = []                                              # list of per-channel squared sums per hop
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
        return -math.inf, [], []
    nhop = min(len(s) for s in per_hop)
    k = int(round(BLOCK / (BLOCK * (1 - OVERLAP))))            # hops per block: 4
    blocks = []
    for b in range(nhop - k + 1):
        z = 0.0
        for c, s in enumerate(per_hop):
            z += weights[c] * sum(s[b:b + k]) / k
        if z <= 0: continue
        blocks.append(-0.691 + 10 * math.log10(z))
    if not blocks:
        return -math.inf, [], []
    gated = [l for l in blocks if l > ABS_GATE]
    if not gated:
        return -math.inf, blocks, []
    # NOTE: the -0.691 offset is already inside every block value, so it must NOT be added again here
    rel = sum(10 ** (l / 10) for l in gated) / len(gated)
    rel_gate = 10 * math.log10(rel) + REL_GATE
    final = [l for l in gated if l > rel_gate]
    if not final:
        return -math.inf, blocks, gated
    mean = sum(10 ** (l / 10) for l in final) / len(final)
    return 10 * math.log10(mean), blocks, final

# ---------------------------------------------------------------- audio I/O (stdlib)
def read_wav(path):
    with wave.open(path, "rb") as w:
        nch, sw, fs, n = w.getnchannels(), w.getsampwidth(), w.getframerate(), w.getnframes()
        raw = w.readframes(n)
    if sw == 1:
        v = [(b - 128) / 128.0 for b in raw]
    elif sw == 2:
        v = [s / 32768.0 for s in struct.unpack("<%dh" % (len(raw) // 2), raw)]
    elif sw == 3:
        v = []
        for i in range(0, len(raw), 3):
            b = raw[i] | (raw[i + 1] << 8) | (raw[i + 2] << 16)
            if b & 0x800000: b -= 1 << 24
            v.append(b / 8388608.0)
    elif sw == 4:
        v = [s / 2147483648.0 for s in struct.unpack("<%di" % (len(raw) // 4), raw)]
    else:
        raise SystemExit(f"{path}: sample width {sw} not supported (16/24/32-bit integer PCM only)")
    ch = [v[c::nch] for c in range(nch)]
    return ch, fs, nch, sw

def write_wav(path, channels, fs, bits=16):
    nch = len(channels); n = min(len(c) for c in channels)
    frames = bytearray()
    peak_clip = 0
    for i in range(n):
        for c in range(nch):
            v = channels[c][i]
            if v > 1.0 or v < -1.0: peak_clip += 1
            v = 0.999969 if v > 0.999969 else (-0.999969 if v < -0.999969 else v)
            if bits == 16:
                frames += struct.pack("<h", int(round(v * 32767)))
            else:
                q = int(round(v * 8388607))
                if q < 0: q += 1 << 24
                frames += bytes((q & 0xFF, (q >> 8) & 0xFF, (q >> 16) & 0xFF))
    with wave.open(path, "wb") as w:
        w.setnchannels(nch); w.setsampwidth(bits // 8); w.setframerate(fs); w.writeframes(bytes(frames))
    return peak_clip

def to_wav_if_needed(path):
    """Return (wav path, temp path or None) — WAV passes through; anything else needs ffmpeg."""
    if path.lower().endswith(".wav"):
        return path, None
    exe = None
    try:
        import imageio_ffmpeg
        exe = imageio_ffmpeg.get_ffmpeg_exe()
    except Exception:
        exe = shutil.which("ffmpeg")
    if not exe:
        raise SystemExit(f"{path}: not a WAV, and ffmpeg is not available to decode it.\n"
                         "  Convert it to WAV first (any player / app already on your machine can), then run again.")
    tmp = tempfile.NamedTemporaryFile(suffix=".wav", delete=False).name
    # keep the channel count: a stereo file is measured as stereo (L/R weight 1.0 each), like any R128 meter
    os.system('"%s" -v error -y -i "%s" -c:a pcm_s16le "%s"' % (exe, path, tmp))
    return tmp, tmp

MODE = "master"
def main(argv):
    a = list(argv)
    def opt(name, default=None, cast=float):
        if name in a:
            i = a.index(name); v = cast(a[i + 1]); del a[i:i + 2]; return v
        return default
    target = opt("--target", -14.0)
    tplim = opt("--tp", -1.0)
    bits = int(opt("--bits", 16, int))
    report_only = "--report-only" in a
    if report_only: a.remove("--report-only")
    src = a[0]
    wav, temp = to_wav_if_needed(src)
    ch, fs, nch, sw = read_wav(wav)
    dur = len(ch[0]) / fs
    L, blocks, gated = integrated(ch, fs)
    tp = true_peak(ch)
    tp_db = 20 * math.log10(tp) if tp > 0 else -math.inf
    print(f"{os.path.basename(src)}: {dur:.2f} s, {nch} ch, {fs} Hz")
    print(f"  loudness (BS.1770 integrated)  {L:6.2f} LUFS   ({len(gated)} of {len(blocks)} blocks passed the gate)")
    print(f"  true peak (4x oversampled)     {tp_db:6.2f} dBTP")
    if report_only:
        if temp: os.unlink(temp)
        return 0
    if len(a) < 2:
        if temp: os.unlink(temp)
        raise SystemExit("need an output path: master_audio.py <in.wav> <out.wav> [--target -14] [--tp -1.0]")
    out = a[1]
    if not math.isfinite(L):
        raise SystemExit("  the file is silent (or shorter than 400 ms) — nothing to master")
    gain = target - L
    gain = min(gain, tplim - tp_db)          # never let the true peak pass the ceiling
    note = "" if abs(gain - (target - L)) < 0.05 else f"  (peak ceiling costs {abs(gain - (target - L)):.2f} dB of loudness)"
    g = 10 ** (gain / 20.0)
    out_ch = [[v * g for v in c] for c in ch]
    os.makedirs(os.path.dirname(os.path.abspath(out)) or ".", exist_ok=True)
    clipped = write_wav(out, out_ch, fs, bits)
    L2, _, _ = integrated(out_ch, fs); tp2 = true_peak(out_ch)
    print(f"  gain applied                   {gain:+.2f} dB{note}")
    print(f"  after                          {L2:6.2f} LUFS / {20 * math.log10(tp2) if tp2 > 0 else -math.inf:6.2f} dBTP"
          f"   (target {target:g} LUFS, ceiling {tplim:g} dBTP)"
          + (f"  WARNING {clipped} samples clipped" if clipped else ""))
    print(f"wrote {out}  ({bits}-bit, {fs} Hz, {len(out_ch[0]) / fs:.2f} s)")
    if temp: os.unlink(temp)
    ok = abs(L2 - target) < 0.3 and (20 * math.log10(tp2) if tp2 > 0 else -99) <= tplim + 0.05
    print("RESULT:", "on target" if ok else "OFF TARGET — check the numbers above")
    return 0 if ok else 1

def selftest():
    """EBU Tech 3341 checks. Note the convention: a test signal's level is given as dBFS *RMS*, so a
    -23 dBFS sine has an amplitude of sqrt(2)*10^(-23/20) (peak -20 dBFS) and reads -23.0 LUFS."""
    fs = 48000; ok = True
    def sine(rms_db, secs=5.0, freq=1000.0, phase=0.0):
        amp = math.sqrt(2) * 10 ** (rms_db / 20.0)
        return [[amp * math.sin(2 * math.pi * freq * i / fs + phase) for i in range(int(fs * secs))]]
    for lvl in (-23.0, -20.0, -14.0, -6.0):
        ch = sine(lvl)
        L, _, _ = integrated(ch, fs)
        good = abs(L - lvl) < 0.1
        ok &= good
        print(f"  {'ok  ' if good else 'FAIL'} 1 kHz sine, {lvl:6.1f} dBFS RMS -> {L:6.2f} LUFS")
    # gating: a loud burst plus a stretch of near silence must not be dragged down by the silence
    loud = sine(-20.0, 2.0)[0]
    quiet = [v * 10 ** (-30 / 20) for v in sine(-20.0, 3.0)[0]]
    L, _, _ = integrated([loud + quiet], fs)
    good = abs(L - (-20.0)) < 0.5; ok &= good
    print(f"  {'ok  ' if good else 'FAIL'} -20 dBFS burst + 30 dB-down tail -> {L:6.2f} LUFS (gate must ignore it)")
    # the classic inter-sample peak case: fs/4 tone at 45 deg -> samples sit 3 dB under the real peak
    fsq = [[0.9 * math.sin(2 * math.pi * (fs / 4) * i / fs + math.pi / 4) for i in range(fs)]]
    sp = 20 * math.log10(max(abs(v) for v in fsq[0]))
    tp = 20 * math.log10(true_peak(fsq))
    good = tp - sp > 2.0; ok &= good
    print(f"  {'ok  ' if good else 'FAIL'} fs/4 tone: sample peak {sp:.2f} vs true peak {tp:.2f} dBTP (must differ by ~3 dB)")
    print("SELFTEST:", "PASS" if ok else "FAIL")
    return 0 if ok else 1

if __name__ == "__main__":
    if "--selftest" in sys.argv:
        sys.exit(selftest())
    if len(sys.argv) < 2 or sys.argv[1] in ("-h", "--help"):
        print(__doc__); sys.exit(0)
    sys.exit(main(sys.argv[1:]))
