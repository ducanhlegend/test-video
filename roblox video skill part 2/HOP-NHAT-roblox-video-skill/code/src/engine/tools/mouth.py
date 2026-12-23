#!/usr/bin/env python3
"""ENGINE tool (Roblox lip sync): voice loudness per video frame (0..1) -> src/videos/<id>/mouth.ts
usage: python3 mouth.py <voice.wav|mp3> <out mouth.ts> [fps=30] [--calib lo,hi]

The Roblox characters open their mouth with this number, but ONLY during their own words
(see talkAt() in src/videos/02_roblox_midnight/set.tsx).

Two things to know before you regenerate a shipped mouth.ts:
1. The shipped 02_roblox_midnight/mouth.ts was made from `public/midnight/voice.wav`. The kit ships only
   `voice.mp3` (lossy). Decoding an mp3 gives slightly different per-frame levels, so a regenerated file is
   close but never identical - and that is expected, not a bug.
2. The 0..1 mapping is normalised over the whole file (20th and 98th percentile). One extra or missing frame
   at the end moves both percentiles a little, so EVERY value shifts. If you need to match an existing file,
   pass its calibration back with --calib lo,hi (the numbers are printed in the header of every mouth.ts
   this script writes, to 6 decimals, so the same input reproduces the same file).
   Measured on 02_roblox_midnight: regenerating from the shipped voice.mp3 gives the same 990 frames but
   values up to 0.5 apart on the 0..1 scale, because the shipped mouth.ts came from the pre-encode WAV and
   the mp3 went through loudnorm (dynamic gain). That is expected; use the original WAV if you want a match.

ffmpeg: uses ffmpeg from PATH if present, otherwise the copy that imageio-ffmpeg ships (pip install
imageio-ffmpeg), which means this works without installing ffmpeg on the machine.
"""
import shutil, subprocess, sys

def ffmpeg_exe():
    exe = shutil.which("ffmpeg")
    if exe:
        return exe
    try:
        import imageio_ffmpeg
        return imageio_ffmpeg.get_ffmpeg_exe()
    except Exception:
        return None

args = [a for a in sys.argv[1:]]
calib = None
if "--calib" in args:
    i = args.index("--calib"); calib = [float(v) for v in args[i + 1].split(",")]; del args[i:i + 2]
if len(args) < 2:
    sys.exit("usage: python3 mouth.py <voice.wav|mp3> <out mouth.ts> [fps=30] [--calib lo,hi]")

import numpy as np
src, out = args[0], args[1]
fps = int(args[2]) if len(args) > 2 else 30
sr = 16000

exe = ffmpeg_exe()
if not exe:
    sys.exit("no ffmpeg found: install nothing - run `pip install imageio-ffmpeg` (it brings its own ffmpeg) "
             "or point PATH at an existing ffmpeg.")
raw = subprocess.run([exe, '-v', 'quiet', '-i', src, '-ac', '1', '-ar', str(sr), '-f', 's16le', '-'],
                     capture_output=True, check=True).stdout
x = np.frombuffer(raw, np.int16).astype(np.float32) / 32768.0
hop = sr // fps
n = len(x) // hop
if n < 3:
    sys.exit(f"{src}: only {n} frames of audio - nothing to analyse")
rms = np.array([np.sqrt(np.mean(x[i * hop:(i + 1) * hop] ** 2) + 1e-12) for i in range(n)])
db = 20 * np.log10(rms + 1e-9)

if calib:
    lo, hi = calib
else:
    lo, hi = float(np.percentile(db, 20)), float(np.percentile(db, 98))
if hi - lo < 1.0:                     # a silent or flat file: do not divide by ~0
    lo, hi = lo, lo + 6.0
v = np.clip((db - lo - 6) / max(1e-6, hi - lo - 6), 0, 1)
v = np.convolve(v, [0.25, 0.5, 0.25], mode='same')          # a little smoothing, no lag

lossy = src.lower().endswith(('.mp3', '.m4a', '.aac', '.ogg'))
with open(out, 'w') as f:
    f.write(f'// voice loudness per frame ({fps} fps, 0..1) from {src.split("/")[-1]} -> mouth opening for lip sync (made by engine/tools/mouth.py)\n')
    f.write(f'// calibration: lo={lo:.6f} dB, hi={hi:.6f} dB  (reuse with --calib {lo:.6f},{hi:.6f} to reproduce this file)\n')
    f.write('export const MOUTH: number[] = [' + ','.join(f'{a:.2f}' for a in v) + '];\n')
print(f'{out}: {n} frames ({n / fps:.1f} s), calibration lo={lo:.2f} dB hi={hi:.2f} dB')
if lossy:
    print(f'note: {src.split("/")[-1]} is a lossy file. A run on the original WAV gives slightly different numbers '
          f'(expected); the frame count and the timing stay the same.')
