"""Checks a voice-over before it is accepted. Run after align.py.
usage: python voice_check.py <narration.wav> <words.json> [--style roblox|legacy]

Reports pace, pauses, level, clipping, noise, integrated loudness and true peak.

Pace depends on the style, and this used to be wrong for Roblox:
  legacy  188 words/min  (measured on the old 2-minute blocky reference; pass 160-215)  <- this was the only target
  roblox  235 words/min  (the Roblox voice trick in R6 speeds the read up x1.25: 188 x 1.25 = 235;
                          pass 204-240, which is the 3.4-4.0 words/second the Roblox rules measure)
So: check the RAW narration against 188, or the FINAL tricked voice against 235. Never the final voice
against 188 - that flags every correct Roblox voice-over. Default is roblox (this kit is Roblox-first)."""
import sys, json, subprocess, os
import numpy as np, imageio_ffmpeg

args = sys.argv[1:]
STYLE = "roblox"
if "--style" in args:
    i = args.index("--style"); STYLE = args[i + 1].lower(); del args[i:i + 2]
STYLES = {"legacy": (188, 160, 215), "roblox": (235, 204, 240)}
if STYLE not in STYLES:
    sys.exit(f"unknown --style {STYLE!r}; use legacy or roblox")
TARGET, LO, HI = STYLES[STYLE]
wav, wj = args[:2]
d = json.load(open(wj, encoding="utf-8")); words, end = d["words"], d["speech_end"]
raw = subprocess.run([imageio_ffmpeg.get_ffmpeg_exe(), "-v", "error", "-i", wav, "-ac", "1", "-ar", "16000", "-f", "s16le", "-"], capture_output=True, check=True).stdout
a = np.frombuffer(raw, np.int16).astype(np.float32) / 32768
start = words[0]["t"]; dur = end - start
wpm = len(words) / dur * 60
gaps = [(words[i + 1]["t"] - words[i]["end"], i) for i in range(len(words) - 1)]
pauses = [g for g in gaps if g[0] >= 0.15]
med = float(np.median([g[0] for g in pauses])) if pauses else 0.0
long = [(round(g, 2), words[i]["w"], words[i + 1]["w"]) for g, i in gaps if g > 0.9]
win = 1600; n = len(a) // win; rms = np.sqrt((a[:n * win].reshape(n, win) ** 2).mean(axis=1) + 1e-12); db = 20 * np.log10(rms)
speech = db[db > -40]; noise = np.percentile(db, 5)
peak = float(np.abs(a).max()); clipped = float((np.abs(a) > 0.985).mean() * 100)
issues = []
def line(name, value, ok, note=""):
    print(f"  {'ok  ' if ok else 'WARN'} {name:26s} {value}{('   ' + note) if note and not ok else ''}")
    if not ok: issues.append(name)
print(f"voice-over: {len(words)} words, speech {start:.2f} to {end:.2f} s ({dur:.1f} s)   [style {STYLE}]")
line("pace", f"{wpm:.0f} words/min (target {TARGET}, pass {LO}-{HI})", LO <= wpm <= HI, "re-record faster" if wpm < LO else "re-record a little slower")
line("pauses (median)", f"{med:.2f} s over {len(pauses)} pauses (target 0.36)", 0.15 <= med <= 0.6 or not pauses)
line("long gaps (> 0.9 s)", f"{len(long)}: {long[:4]}", True)
line("silence before first word", f"{start:.2f} s", start < 0.6, "trim the start of the file")
line("speech level", f"{np.median(speech):.1f} dBFS median", np.median(speech) > -35, "recorded very quietly")
line("peak / clipping", f"peak {20 * np.log10(max(peak, 1e-6)):.1f} dBFS, {clipped:.3f} % clipped samples", clipped < 0.05, "the recording clips; lower the input gain")
line("background noise", f"{noise:.1f} dBFS (speech is {np.median(speech) - noise:.0f} dB above it)", np.median(speech) - noise > 25, "noisy room or microphone")
# loudness + true peak (BS.1770-4). The kit's rule is a -14 LUFS master; this shows how far the voice is from it.
try:
    sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
    import master_audio as M
    ch, fs_r, nch, sw = M.read_wav(M.to_wav_if_needed(wav)[0])
    L, _, _ = M.integrated(ch, fs_r)
    tp = M.true_peak(ch); tp_db = 20 * np.log10(tp) if tp > 0 else float("-inf")
    line("loudness (integrated)", f"{L:.1f} LUFS", L > -30, "very quiet: raise the recording level")
    line("true peak (4x)", f"{tp_db:+.1f} dBTP", tp_db <= -1.0, "peaks above -1 dBTP clip when encoded: lower the gain")
    print(f"  note   this is the VOICE only. The -14 LUFS rule applies to the mixed master; mix_audio.py now does it.")
except Exception as e:
    print(f"  info   loudness not measured ({e})")

print("long gaps are fine where a sound word (shown, not spoken) is planned; otherwise they slow the video down.")
print("if this voice went through voice_roblox.sh (pitch x1.36, speed x1.25), use --style roblox.")
print("RESULT:", "no problems found" if not issues else "check: " + ", ".join(issues))
