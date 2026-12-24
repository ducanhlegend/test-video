# 00 — NGUỒN GỐC VÀ ĐỘ TIN CẬY CỦA TỪNG CON SỐ

Mọi con số trong gói này đều rơi vào một trong năm loại dưới đây. **Trước khi dùng một con số để quyết định, hãy biết nó thuộc loại nào.** Nếu một con số không có nhãn, hãy coi nó là `[SOẠN]`.

| Nhãn | Nghĩa | Cách xử lý |
|---|---|---|
| `[ĐO-N]` | Tác giả gói **đo trên N video của người khác**, có phương pháp đếm | Tin được, nhưng chỉ đúng cho đúng kênh/đúng phong cách đã đo |
| `[ĐO-T]` | **Đo trên chính video của tác giả** (số lỗi, số khung, thời lượng) | Tin được về mặt kỹ thuật; không phải chuẩn thẩm mỹ |
| `[SOẠN]` | Luật do tác giả **đúc kết từ kinh nghiệm**, không có phép đo kèm | Dùng làm mặc định; gặp mâu thuẫn thì đo lại |
| `[QUY ĐỔI]` | **Tôi** tính ra từ dữ liệu có trong gói (ví dụ: độ cao mặt trời → ClockTime) | Đúng về số học, sai số do quy đổi — kiểm bằng ảnh |
| `[SUY LUẬN]` | **Tôi** suy ra, **chưa đo** (ví dụ: số tiếng Việt cho 2 phút) | Chỉ dùng làm điểm khởi đầu, **phải đo lại** |

---

## 1. Bảng số liệu chính

### Truyện & nhịp
| Con số | Nguồn | Nhãn |
|---|---|---|
| Roblox story: hit ở **1:45–2:40**, tối thiểu **60 s** | `SKILL.md`, `R1_STORY.md` | `[ĐO-N]` 61 short, 4 kênh |
| **Nói 3.4–4.0 từ/giây** khi đang nói; **2.3–2.8 từ/giây** tính cả video (có nhịp chỉ nhạc) | `SKILL.md` | `[ĐO-N]` |
| Luật 1 câu **≤ 12 từ**, nói ra **trước 5 s**, "giá phải trả" lộ **trước 10 s** | `R1_STORY.md` | `[ĐO-N]` tương quan hit/flop |
| Twist phải thấy trong **một hình** | `R1_STORY.md` | `[SOẠN]` |
| Nhân vật thắng **nhờ yếu điểm**; câu cuối **gọi lại luật** | `R1_STORY.md`, `02_STORY_FORMULA.md` | `[ĐO-N]` (mẫu hit đều vậy) |
| Kịch bản **370–435 từ** cho ~2 phút @ **188 wpm** | gói cũ `title-script-style.md` | `[ĐO-N]` 10 video, 1 kênh — **188 là mốc của bản thu gốc**, sau mẹo ×1.25 thành **235 wpm** (204–240). Đo trên phim 02: 231.7 wpm thực, 185.4 trước mẹo |
| 188 wpm (legacy) vs **235 wpm** (roblox) | `measurement/tools/voice_check.py --style` | `[ĐO-T]` tái lập được |
| Khoảng lặng median **0.36 s** | gói cũ `lab/profile-mau.json`, `voice_check.py` | `[ĐO-T]` video 61.2 s |

### Hình & máy quay
| Con số | Nguồn | Nhãn |
|---|---|---|
| **Noobified**: 75–90 cảnh, cảnh 1.8–2.1 s, 25–40 % khung có máy quay động | `R2_DIRECTING.md` | `[ĐO-N]` |
| **R6Rants**: 85–135 cảnh, cảnh 1.1–1.6 s, gần như tĩnh + push nhỏ | `R2_DIRECTING.md` | `[ĐO-N]` |
| **SensBlox**: 25–35 cảnh, cảnh 3.5–4.7 s, 75–90 % khung động | `R2_DIRECTING.md` | `[ĐO-N]` |
| Ricks Clips: **~1 cú cắt cứng/video, 13 dissolve, ASL 4.2 s, 77 % khung động, push-in 53 %, đỉnh vận tốc ~40 % thời gian take, ease-in 0.51 / ease-out 0.39** | `03_CAMERA_GRAMMAR.md` | `[ĐO-N]` (13 clip) |
| FOV dọc **65–75°** cho cảnh thường | `03_CAMERA_GRAMMAR.md` | `[ĐO-N]` |
| Push-in cho từ khoá: **1.08–1.15** | `R2_DIRECTING.md` | `[SOẠN]` |
| 93–96 % khung có chuyển động, cảnh trung bình **~1.5 s** | gói cũ (phân tích video YouTube trước đây) | `[ĐO-N]` **1 kênh cắt nhanh** — không dùng cho Roblox 2 phút |

### Nhân vật, sáng, thế giới
| Con số | Nguồn | Nhãn |
|---|---|---|
| **10 nhân vật Roblox × 12 biểu cảm** | `R3_CHARACTERS.md`, `library/roblox/CHARACTERS.md` | `[ĐO-T]` (rig thật trong `code/src/engine/chars`) |
| Mặt bệt/tối: key lệch camera **~45°**, hơi cao, + **đèn sau** | `R3`, `R4` | `[ĐO-T]` (giám khảo chấm mặt 3/10 rồi sửa) |
| **7 chế độ sáng** `rbxsoft/rbxday/rbxdayin/rbxhouse/rbxnight/rbxkitchen` (+ `roblox` cũ đóng băng) | `R4_LIGHT.md`, `code/src/engine/look/look.ts` | `[ĐO-T]` |
| Bóng của kênh lớn **gần như xám**, không tím; nắng **trắng tuyệt đối**; trời tràn xanh vào bóng | `R4_LIGHT.md` | `[ĐO-N]` |
| Thị trấn: đường **400 m, 54 nhà, 2 ngã tư**, có tháp nước/nhà thờ/cột điện/cửa hàng/xe kem | `R5_TOWN.md` | `[ĐO-T]` |

### Tiếng & giọng
| Con số | Nguồn | Nhãn |
|---|---|---|
| Pitch **×1.36**, speed **×1.25**, ~**200 Hz** | `R6_VOICE_SOUND.md` | `[SOẠN]` + `[ĐO-T]` (đã nghe duyệt) |
| Master **−14 LUFS**; bed thấp hơn giọng **10–15 dB** | `R6`, `02_STORY_FORMULA.md` | `[SOẠN]` — **nay đã được thực thi** bởi `master_audio.py`/`mix_audio.py` (bản 1.1). Trước đó chỉ là câu trong tài liệu: mixer cho ra −11.2 LUFS / +0.2 dBTP (đo bằng ffmpeg) |
| Bed **−7 dB** dưới giọng (gói cũ) → **−11 dB** (mặc định từ bản 1.1, theo 10–15 dB của `R2`/`R6`) | gói cũ `mix_audio.py --bed-db 7`; mới: `--bed-db 11` | `[ĐO-T]` video 61.2 s đời cũ; 11 dB là `[SOẠN]` theo luật Roblox |
| Caption **1–3 từ**, đậm trắng viền tối, ~**70 %** chiều cao khung, từ khoá **vàng** | `02_STORY_FORMULA.md`, `R2`, gói cũ (71 %) | `[ĐO-N]` + `[ĐO-T]` |
| Timestamp từng từ: Whisper → `timeline.py` → `mouth.py` (miệng khớp âm) | `R6_VOICE_SOUND.md` | `[ĐO-T]` |

### Kiểm tra
| Con số | Nguồn | Nhãn |
|---|---|---|
| Video 1 bản v2: **7,906 lỗi khung hình / 1,511 khung**; bản v3: **0** | `06_CHECKS.md`, `ENGINE.md` | `[ĐO-T]` |
| 7 cổng cứng: LOGIC / FLOOR / CAMIN / CAMFACE / CROP / OCCL / FGBLOCK | `06_CHECKS.md`, `code/src/engine/check/` | `[ĐO-T]` |
| **70 % đo + 30 % mắt người**, mục tiêu **≥ 85/100**, 8 hạng mục có trọng số | gói cũ `qa_score.py` | `[SOẠN]` + `[ĐO-T]` |

---

## 2. Quy tắc chọn số khi hai gói nói khác nhau

1. **Số Roblox thắng số chung** — `references/roblox/R*` là bản đo riêng cho đúng loại video bạn làm.
2. **Số theo kênh thắng số trung bình** — luôn chốt "video này theo kênh nào" trước, rồi bám đúng cột đó.
3. **Số sau thắng số trước** — v3 (2026-11) sau gói cũ; gói cũ sau các phân tích tay.
4. **Số đo trên chính máy mình thắng số đọc ở đâu đó** — kể cả số trong gói này, nếu bạn đo được video của bạn.
5. **Mâu thuẫn không giải được bằng suy luận thì đo.** Đừng chọn theo cảm giác.

Chi tiết 7 điểm xung đột và bên thắng: `MERGE-REPORT.md` §5.

---

## 3. Tự đo trong 10 phút (khi không tin số nào)

```bash
# 1) Nhịp và độ dài cảnh của video tham chiếu
python3 measurement/tools/qa_score.py profile <video-tham-chieu.mp4> measurement/lab/moi
# → đọc shot_mean, shot_median, cuts_per_min, static_fraction, motion_median trong profile.json

# 2) Tốc độ đọc thật của bản thu tiếng Việt
python3 measurement/tools/align.py narration.wav script.txt words.json
python3 measurement/tools/voice_check.py narration.wav words.json
# → wpm thực tế của tiếng Việt; dùng số này thay cho 188 wpm

# 3) Kịch bản có lặp câu người khác không
python3 measurement/tools/script_check.py script.txt --ngrams measurement/lab/samples_ngrams.json
```

`qa_score.py profile` là công cụ duy nhất trong gói tự tạo hồ sơ mới — dùng nó mỗi khi đổi kênh tham chiếu hoặc đổi ngôn ngữ.

---

## 4. Ba câu để tự nhắc

- Con số không có nguồn là **ý kiến**.
- Một kênh không phải **chuẩn của mọi kênh**.
- Đo trên **video tiếng Anh** rồi áp nguyên sang **tiếng Việt** là lỗi phổ biến nhất — xem `README-VI.md` §5.
