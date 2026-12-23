---
name: animated-shorts-kit
description: Make viral-style animated story shorts (YouTube Shorts, TikTok, Reels) with Claude, Three.js and Remotion, in two styles - Ricks Clips style (flat 2D characters in a 3D toon world) and Roblox "In this town..." lore shorts (Roblox-style characters, town, house, shops, ice-cream truck, day/night light). Use when someone wants to plan, write, build, check or improve an animated short, or a Roblox story short.
---

# Animated Shorts Kit — version 3 (Version Six)

Built during the Version Six videos 1-4: a shopping-cart story and a parking-meter story (Ricks Clips style),
and "Midnight Ice Cream" (Roblox style). It gets you a working base on day one. Your story and your own fixes do the rest.

## Step 0 — always ask the style first
"Which style do you want to make? ① **Ricks Clips style** (flat 2D characters in a 3D toon world, true/strange-fact stories, 45-65 s)
② **Roblox 'In this town…'** (Roblox-style characters in a Roblox town, lore story with one strange rule, 1-2.5 min)."
Then read ONLY that style's files. **The two styles never mix** (light, characters, sets, story rules are different).

| | Ricks Clips style | Roblox style |
|---|---|---|
| Story | `references/02_STORY_FORMULA.md` | `references/roblox/R1_STORY.md` |
| Camera / directing | `references/03_CAMERA_GRAMMAR.md` | `references/03_CAMERA_GRAMMAR.md` + `references/roblox/R2_DIRECTING.md` |
| Characters | `references/04_SHAPE_GUIDE.md`, `library/ricks-clips/characters/` (20) | `references/roblox/R3_CHARACTERS.md`, `library/roblox/` (10 × 12 expressions) |
| Light | `references/07_BASIC_LIGHT.md`, `references/08_PREMIUM_LIGHT.md` (Lite / Full) | `references/roblox/R4_LIGHT.md` (day street, day rooms, night) |
| World / sets | `library/ricks-clips/environments/` (grocery store, 1930s downtown) | `references/roblox/R5_TOWN.md` (400 m street, houses, full house, shops, truck) |
| Voice + sound | `02_STORY_FORMULA.md` (sound section) | `references/roblox/R6_VOICE_SOUND.md` (pitch ×1.36, speed ×1.25, lip sync) |
| Example video | `code/src/videos/01_example` | `02_roblox_midnight` (night, final film) · `03_roblox_10s` (10 s starter) · `04_roblox_day_house` (day, full house, shops) |

Shared by both: `references/01_WORKFLOW.md`, `05_AGENT_TEAM.md`, `06_CHECKS.md`, `references/roblox/R7_BUILD_YOUR_WORLD.md` (how to grow the kit), `code/` (one engine, `code/CODE_README.md`).

## How to work with the user
1. Style first (Step 0). Then the language.
2. Story first, always. Help the user find a story that would shock them; fact-check true stories; check nobody made the same short.
   Ricks Clips: 45-65 s. **Roblox: at least 60 s (hits are 1:45-2:40)** with every rule in `R1_STORY.md`.
   The user must read the story and feel it. If it does nothing to them, change it before building anything.
3. Plan: reuse what the kit has (characters, sets, props, light) **as long as the story stays strong**.
   Never bend the story to fit the kit. If the story needs a school, a forest or a shop interior, build it in the same style (R7).
4. **Build only the first ~10 s first** (start from `03_roblox_10s` or `01_example`). Check characters, light and camera. Then the rest.
5. Run the gates (`06_CHECKS.md`) with code. Render on the user's own computer (`code/render.command`), never long renders in a cloud sandbox.
6. Watch the WHOLE preview (contact sheets every ~0.5 s) before saying "done". Measure against reference frames with numbers.
7. Keep every version (v1, v2, v3…). A "final polish" can make it worse; then go back.
8. The user is the final judge.

---

<!-- Phần dưới do bản hợp nhất thêm vào ngày 2026-12-22. Toàn bộ văn bản phía trên giữ nguyên, không sửa một chữ. -->

## Bổ sung của bản hợp nhất (không phải v3 gốc)
- **LUẬT 0 — `docs/KHONG-CAI-DAT.md`:** KHÔNG cài đặt/tải/ghi phần mềm hay tệp lớn lên máy người dùng (Node.js, Python, pip, npm/npx, ffmpeg, winget/choco, model AI, Chromium, plugin Studio). Máy họ gần đầy. Chỉ đọc + tính + viết văn bản; mọi thứ có thể ghi/tải phải hỏi trước và nói rõ dung lượng + cách gỡ. **Luật này đứng trên mọi hướng dẫn khác trong gói**, kể cả `code/CODE_README.md` và `docs/CAI-DAT-VA-CHAY.md`.
- `README-VI.md` — điểm vào tiếng Việt: 3 cách dùng, luật phải thuộc, cách đổi sang video tiếng Việt.
- `MERGE-REPORT.md` — gói này = `2.rar` (nền) + bộ đo & âm thanh của `1.rar`; danh sách trùng đã bỏ; 7 điểm xung đột số liệu và bên thắng.
- `references/00_NGUON-VA-DO-TIN-CAY.md` — **đọc trước khi dùng bất kỳ con số nào**: nhãn `[ĐO-N] [ĐO-T] [SOẠN] [QUY ĐỔI] [SUY LUẬN]`.
- `measurement/` — 12 công cụ đo (script_check, qa_score, align, voice_check, tighten_pauses, mix_audio, verify_final, board_sheet, sfx_*) + `lab/profile-mau.json`. Chạy **trước** (kịch bản, giọng) và **sau** (video) khi render.
- `docs/STUDIO-MCP-BRIDGE.md` — dùng gói này với Roblox Studio qua MCP: bảng quy đổi 7 preset sáng sang `Lighting`, công thức `K()` → `Camera.CFrame`, 5/7 cổng cứng dựng lại bằng raycast.
- `docs/CAI-DAT-VA-CHAY.md` — cài Node/ffmpeg/Python, lệnh chạy, lỗi thường gặp (chỉ đọc nếu người dùng chủ động muốn cài; mặc định là không).
- `sounds/INDEX.md` — danh mục 28 tiếng + SHA-256 + giấy tờ nguồn (credits/usage đã cứu khỏi `1.rar`; tệp WAV không nhân bản).
- `docs/SUA-LOI-2026-12-22.md` — **bản 1.1**: 12 lỗi đã sửa kèm số đo kiểm chéo. Quan trọng nhất: `measurement/tools/master_audio.py` (mới, Python thuần) + `mix_audio.py` nay tự master **−14 LUFS / −1 dBTP**; `voice_check.py --style roblox` (235 wpm, không phải 188); `script_check.py --seconds/--family roblox`; `tighten_pauses.py` không còn crash.
