#!/usr/bin/env bash
# selftest.sh - kiem chinh cac tool cua goi ky nang nay truoc khi dung.
#
#   bash tools/selftest.sh          # kiem tool + dau vao xau (nhanh, ~10 s)
#   bash tools/selftest.sh --full   # them: chay tren templates/ va do 1 file that
#
# Chi dung python3 (thu vien chuan). Khong cai gi, khong tai gi.
# Ma thoat: 0 = tat ca dat, 1 = co ca hong.

set -u
cd "$(dirname "$0")/.." || exit 2

FULL=0
[ "${1:-}" = "--full" ] && FULL=1

PY=python3
command -v "$PY" >/dev/null 2>&1 || { echo "LOI: khong tim thay python3"; exit 2; }

TMP=$(mktemp -d 2>/dev/null || mktemp -d -t animstory)
trap 'rm -rf "$TMP"' EXIT

PASS=0; FAIL=0
ok()   { PASS=$((PASS+1)); printf '  [OK]   %s\n' "$1"; }
bad()  { FAIL=$((FAIL+1)); printf '  [FAIL] %s\n' "$1"; }

# run <mo ta> <ma thoat mong doi> <lenh...>
run() {
  local desc="$1" want="$2"; shift 2
  local out rc
  out=$("$@" 2>&1); rc=$?
  if [ "$rc" -eq "$want" ]; then ok "$desc (exit $rc)"; else
    bad "$desc — mong exit $want, nhan $rc"; printf '%s\n' "$out" | sed 's/^/         /' | head -12
  fi
}

echo "== 1. Cu phap Python =="
for f in tools/*.py; do
  if "$PY" -m py_compile "$f" 2>"$TMP/pyc.err"; then ok "py_compile $f"; else
    bad "py_compile $f"; sed 's/^/         /' "$TMP/pyc.err" | head -5; fi
done
rm -rf tools/__pycache__

echo "== 2. loudness.py selftest noi bo =="
run "loudness --selftest" 0 "$PY" tools/loudness.py --selftest

echo "== 3. script_stats.py tren templates/ =="
run "script mau dat" 0 "$PY" tools/script_stats.py templates/script-template.txt --seconds 60 --check story
if "$PY" tools/script_stats.py templates/script-template.txt --json >"$TMP/s.json" 2>&1 \
   && "$PY" -c "import json,sys; d=json.load(open('$TMP/s.json')); sys.exit(0 if d['words']>0 else 1)"; then
  ok "--json la JSON hop le"
else
  bad "--json la JSON hop le"
fi

echo "== 4. script_stats.py voi dau vao xau =="
printf '[B]\nNo di vao nha.\nNo thay cua mo.\nNo dung lai.\n' >"$TMP/b_first.txt"
run "mo dau bang [B] -> khong dat" 1 "$PY" tools/script_stats.py "$TMP/b_first.txt"

printf '[A]\nToi mo cua.\n[A]\nToi di vao.\n[B]\nNo dung do.\n[C]\nMoi thu toi dien ra.\n[A]\nToi chay.\n' >"$TMP/many.txt"
run "qua nhieu lan chuyen ngoi -> khong dat" 1 "$PY" tools/script_stats.py "$TMP/many.txt"

printf 'Toi mo cua.\nToi di vao.\n' >"$TMP/short.txt"
run "script 10 tu -> bao qua ngan, khong crash" 1 "$PY" tools/script_stats.py "$TMP/short.txt" --seconds 60

printf '[C]\nNo mo cua.\nBen trong, toi thay mot can phong.\n' >"$TMP/mixed.txt"
run "doan C co 'toi' -> khong dat" 1 "$PY" tools/script_stats.py "$TMP/mixed.txt"

printf '# chi co ghi chu\n\n' >"$TMP/empty.txt"
run "script rong -> loi ro rang" 1 "$PY" tools/script_stats.py "$TMP/empty.txt"

printf '[A]\nToi mo cua.\n' >"$TMP/nomark.txt"
printf 'Toi mo cua.\nToi buoc vao.\n' >"$TMP/nomark2.txt"
run "khong co marker -> van do duoc (canh bao)" 1 "$PY" tools/script_stats.py "$TMP/nomark2.txt" --seconds 5

run "file khong ton tai -> exit 2" 2 "$PY" tools/script_stats.py "$TMP/khong-co.txt"

echo "== 5. shotlist_check.py tren templates/ =="
run "shot list mau dat" 0 "$PY" tools/shotlist_check.py templates/shotlist.csv --seconds 60

echo "== 6. shotlist_check.py voi dau vao xau =="
{
  echo "shot,beat,start,dur,size,angle,motion,caption,why"
  echo "1,1,0,3,WS,front,push,a,b"
} >"$TMP/one.csv"
run "chi 1 canh -> thieu nhip" 1 "$PY" tools/shotlist_check.py "$TMP/one.csv"

: >"$TMP/empty.csv"
run "file rong -> khong dat, khong crash" 1 "$PY" tools/shotlist_check.py "$TMP/empty.csv"

{
  echo "shot,beat,start,dur,size,angle,motion,caption,why"
  echo "1,1,0,3,WS,front,push,a,b"
} >"$TMP/nocol.csv"
"$PY" - "$TMP/nocol.csv" <<'PY'
import sys
p=sys.argv[1]; s=open(p,encoding='utf-8').read().splitlines()
s=[l.replace(',why','') for l in s]; open(p,'w',encoding='utf-8').write("\n".join(s)+"\n")
PY
run "thieu cot 'why' -> exit 2" 2 "$PY" tools/shotlist_check.py "$TMP/nocol.csv"

"$PY" - "$TMP/bad.csv" <<'PY'
import csv, sys
src = list(csv.DictReader(open('templates/shotlist.csv', encoding='utf-8')))
src[0]['why'] = ''
src[1]['caption'] = 'mot hai ba bon'
src[2]['motion'] = 'static'; src[3]['motion'] = 'static'; src[4]['motion'] = 'static'
for r in src:
    if r['beat'] == '9': r['beat'] = '8'
w = csv.DictWriter(open(sys.argv[1], 'w', encoding='utf-8', newline=''), fieldnames=src[0].keys())
w.writeheader(); w.writerows(src)
PY
run "why trong + caption 4 tu + 3 static + thieu nhip 9 -> khong dat" 1 \
    "$PY" tools/shotlist_check.py "$TMP/bad.csv"

if "$PY" tools/shotlist_check.py "$TMP/bad.csv" 2>&1 | grep -q "static"; then
  ok "bao cao co dong 'static shots'"
else
  bad "bao cao co dong 'static shots'"
fi

echo "== 7. loudness.py voi dau vao xau =="
"$PY" - "$TMP" <<'PY'
import sys, os, wave, struct, math
d = sys.argv[1]
w = wave.open(os.path.join(d, 'sil.wav'), 'wb'); w.setnchannels(1); w.setsampwidth(2); w.setframerate(48000)
w.writeframes(b'\x00\x00' * 96000); w.close()
w = wave.open(os.path.join(d, 'tiny.wav'), 'wb'); w.setnchannels(1); w.setsampwidth(2); w.setframerate(48000)
w.writeframes(b'\x00\x10' * 2400); w.close()
open(os.path.join(d, 'broken.wav'), 'wb').write(b'RIFFxxxxWAVEjunk')
PY
run "wav im lang -> khong dat, khong chia 0" 1 "$PY" tools/loudness.py "$TMP/sil.wav"
run "wav 0.05 s -> bao qua ngan" 1 "$PY" tools/loudness.py "$TMP/tiny.wav"
run "wav hong -> exit 2" 2 "$PY" tools/loudness.py "$TMP/broken.wav"
run "file khong ton tai -> exit 2" 2 "$PY" tools/loudness.py "$TMP/khong-co.wav"

if [ "$FULL" -eq 1 ]; then
  echo "== 8. (--full) file that 45 s =="
  "$PY" - "$TMP/v.wav" <<'PY'
import sys, wave, struct, math
fs, secs = 48000, 45
n = fs * secs; fr = bytearray()
for i in range(n):
    t = i / fs
    env = 0.5 + 0.5 * math.sin(2 * math.pi * 0.8 * t)
    v = 0.22 * env * (math.sin(2 * math.pi * 160 * t) + 0.4 * math.sin(2 * math.pi * 320 * t))
    fr += struct.pack('<h', int(max(-1, min(1, v)) * 32767))
w = wave.open(sys.argv[1], 'wb'); w.setnchannels(1); w.setsampwidth(2); w.setframerate(fs)
w.writeframes(bytes(fr)); w.close()
PY
  run "do file 45 s (khong crash, co ket qua)" 1 "$PY" tools/loudness.py "$TMP/v.wav"
  "$PY" tools/loudness.py "$TMP/v.wav" | grep -q "LUFS" && ok "co in chi so LUFS" || bad "co in chi so LUFS"
  run "shotlist --json hop le" 0 bash -c "$PY tools/shotlist_check.py templates/shotlist.csv --json | $PY -c 'import json,sys; d=json.load(sys.stdin); sys.exit(0 if d[\"rows\"]>0 else 1)'"
fi

echo
echo "-----------------------------------------"
printf 'DAT: %d   HONG: %d\n' "$PASS" "$FAIL"
[ "$FAIL" -eq 0 ] && echo "selftest: TAT CA DAT" || echo "selftest: CO CA HONG"
[ "$FAIL" -eq 0 ] && exit 0 || exit 1
