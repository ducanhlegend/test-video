#!/bin/bash
# Tự kiểm bộ công cụ đo — chạy được trên máy sạch, KHÔNG cài gì, KHÔNG tải gì.
# usage:  bash measurement/selftest.sh
# Mỗi dòng in "ok" hoặc "THIẾU": "THIẾU" nghĩa là máy chưa có thư viện cho công cụ đó, không phải gói hỏng.
set -u
HERE="$(cd "$(dirname "$0")" && pwd)"
PY="${PYTHON:-python3}"
TMP="$(mktemp -d 2>/dev/null || echo /tmp/selftest.$$)"; mkdir -p "$TMP"
pass=0; miss=0; fail=0
say_ok(){ echo "  ok      $1"; pass=$((pass+1)); }
say_miss(){ echo "  THIẾU   $1"; miss=$((miss+1)); }
say_fail(){ echo "  HỎNG    $1"; fail=$((fail+1)); }

echo "1) master_audio.py — chỉ cần Python chuẩn"
if out=$("$PY" "$HERE/tools/master_audio.py" --selftest 2>&1); then
  echo "$out" | sed 's/^/     /'; say_ok "loudness/true peak khớp mẫu EBU"
else
  echo "$out" | tail -3 | sed 's/^/     /'; say_fail "master_audio --selftest"
fi

echo "2) script_check.py — cần gì cũng không"
if out=$("$PY" "$HERE/tools/script_check.py" "$HERE/example/script.txt" --seconds 11 2>&1); then
  echo "$out" | grep -E "RESULT|CHECK|WARN" | head -3 | sed 's/^/     /'; say_ok "chạy được (các mục CHECK ở đây là bình thường với kịch bản 11 giây)"
else
  say_fail "script_check"
fi

echo "3) numpy — cần cho mix_audio / voice_check / tighten_pauses / qa_score"
if "$PY" -c "import numpy" 2>/dev/null; then
  say_ok "numpy có sẵn"
  echo "4) tighten_pauses.py — ca KHÔNG có pause (từng gây ValueError)"
  "$PY" - "$TMP" <<'PYEOF'
import json, math, struct, sys, wave
tmp = sys.argv[1]; sr = 16000; n = int(sr * 4)
with wave.open(tmp + "/nopause.wav", "wb") as f:
    f.setnchannels(1); f.setsampwidth(2); f.setframerate(sr)
    f.writeframes(struct.pack("<%dh" % n, *[int(20000 * math.sin(2 * math.pi * 200 * i / sr)) for i in range(n)]))
json.dump({"words": [{"w": "w%d" % i, "t": i * 0.25, "end": i * 0.25 + 0.22} for i in range(15)], "speech_end": 3.72},
          open(tmp + "/nopause.json", "w"))
PYEOF
  if out=$("$PY" "$HERE/tools/tighten_pauses.py" "$TMP/nopause.wav" "$TMP/nopause.json" "$TMP/out.wav" 2>&1); then
    echo "$out" | head -2 | sed 's/^/     /'; say_ok "exit 0, không crash"
  else
    echo "$out" | tail -3 | sed 's/^/     /'; say_fail "tighten_pauses vẫn crash"
  fi
else
  say_miss "numpy (mix_audio, voice_check, tighten_pauses, qa_score chưa chạy được)"
fi

echo "5) ffmpeg — cần để đọc mp3 và cho mouth.py"
if command -v ffmpeg >/dev/null 2>&1; then say_ok "ffmpeg trong PATH"
elif "$PY" -c "import imageio_ffmpeg; imageio_ffmpeg.get_ffmpeg_exe()" 2>/dev/null; then say_ok "không có ffmpeg hệ thống, nhưng imageio-ffmpeg có bản riêng (mouth.py tự dùng)"
else say_miss "không có ffmpeg (chỉ ảnh hưởng mp3 và mouth.py; WAV vẫn master được)"; fi

echo "6) faster-whisper — chỉ cần cho align.py (mốc từng từ)"
if "$PY" -c "import faster_whisper" 2>/dev/null; then say_ok "có sẵn"; else say_miss "chưa có (bỏ qua align.py, caption làm tay)"; fi

rm -rf "$TMP"
echo
echo "KẾT QUẢ: $pass ok, $miss thiếu thư viện, $fail hỏng"
echo "Thiếu thư viện KHÔNG phải lỗi gói: xem docs/KHONG-CAI-DAT.md để biết dùng được gì mà không cần cài."
[ "$fail" -eq 0 ]
