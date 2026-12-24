# TIẾNG — MỘT GIỌNG, BA LỚP, HAI CON SỐ

> Trong video hoạt hình 60 giây, **tiếng là thứ giữ người xem**, hình chỉ minh hoạ. Sai một con số (LUFS)
> là YouTube hạ âm lượng; sai một nguyên tắc (đổi giọng khi đổi ngôi) là người xem mất phương hướng.

---

## 1. Một giọng duy nhất

**Đổi ngôi kể KHÔNG đổi giọng.** Cùng một người đọc, cùng micro, cùng khoảng cách, cùng tốc độ nền.
Chỉ có ba thứ được đổi:

| Đổi gì | Ngôi 1 `[A]` | Ngôi 3 `[B]` hạn chế | Ngôi 3 `[C]` toàn tri |
|---|---|---|---|
| Tốc độ | 2.4–2.8 từ/giây | 2.2–2.5 | 2.3–2.7 |
| Quãng nghỉ trước câu quan trọng | 0.25–0.4 s | 0.3–0.5 s | 0.2–0.3 s |
| Âm lượng tương đối | 0 dB (mốc) | −1 dB | −1.5 dB |

Không đổi: **cao độ nền, chất giọng, micro, reverb.** Không thêm hiệu ứng "giọng ma" cho ngôi 3 — đó là mẹo rẻ và
làm video giống parody.

**Đường ghi (nếu người dùng tự đọc):** 1 lần, phòng nhỏ, micro cách 20–25 cm, **không** cắt từng câu rồi ghép
(ghép câu tạo ra "giọng robot" do mất hơi thở).

---

## 2. Ba lớp tiếng

| Lớp | Nội dung | Mức | Ghi chú |
|---|---|---|---|
| **Lời kể** | 1 track, toàn bộ script | **0 dB (mốc)** | mono hoặc stereo, 48 kHz |
| **Bed nhạc** | không lời, loop được, 1 track | **−15 dB đến −10 dB** so với lời | xem §3 |
| **SFX chỉ điểm** | 3–6 tiếng, mỗi tiếng một lần | **−18 dB đến −12 dB** | dùng cho cầu nối chuyển ngôi và twist |

**SFX bắt buộc có (4 tiếng):**
1. **Tiếng cắt** ở mỗi lần chuyển ngôi (whoosh ngắn 0.2 s) — đây là một trong ba phần của cầu nối.
2. **Tiếng "vật"** ở nhịp gieo (cảnh 2–3) — phải nghe lại được y nguyên ở cảnh twist.
3. **Tiếng im** (0.4–0.6 s **tắt hết** nhạc + SFX, chỉ còn lời) ngay trước khung twist.
4. **Tiếng kết** ở câu cuối — nhỏ hơn tiếng vật 3 dB.

> Luật: **cùng một tiếng cho cùng một vật.** Nếu cảnh 3 có tiếng "kẽo kẹt", cảnh twist phải là **đúng** tiếng đó.

---

## 3. Nhạc bed — 5 luật

1. **Không lời.** Lời hát cạnh tranh trực tiếp với lời kể.
2. **Loop 30–60 s**, không có cao trào mạnh (cao trào của bạn là twist, không phải của nhạc).
3. **Vào ở giây 0.5–1.0**, không vào đúng giây 0 (nghe như quảng cáo).
4. **Nhỏ dần ở 2 giây cuối** (`fade out` 1.5–2 s). Đừng cắt phựt.
5. **Nhường chỗ:** khi lời kể nói, bed tự giảm thêm **3–6 dB** (sidechain/ducking) — nếu app không có, hạ tay
   bằng cách vẽ đường volume.

**Con số để nhớ:** bed **−12 dB** so với lời là mức "an toàn" cho hầu hết nhạc nền; −15 dB là "rất nhẹ";
−10 dB là "dày" (chỉ dùng khi lời kể có quãng nghỉ nhiều).

---

## 4. Hai con số phải đạt (không thương lượng)

| Chỉ số | Đích | Vì sao |
|---|---|---|
| **Loudness tích hợp** | **−14 LUFS** (±0.5) | YouTube chuẩn hoá về đây; cao hơn → bị hạ, thấp hơn → nghe nhỏ |
| **True peak** | **≤ −1.0 dBTP** | chừa headroom cho bộ giải mã AAC của YouTube |

Đo bằng `tools/loudness.py` (Python thuần, không cần cài gì) hoặc bằng app dựng nếu có đồng hồ LUFS.

```bash
python3 tools/loudness.py final.wav
# → integrated LUFS, true peak, khoảng cách tới đích, và mức gain cần áp
```

Nếu lệch: áp đúng gain mà tool in ra **một lần**, đo lại, đừng chỉnh bằng tai.

---

## 5. Thứ tự trộn (đừng đảo)

```
1. Chuẩn hoá lời kể về −14 LUFS (một mình nó)
2. Đặt bed ở −12 dB so với lời
3. Đặt 4 SFX theo §2
4. Nghe lại toàn bộ, chỉnh tay các chỗ lời bị chìm
5. Đo master → nếu lệch, áp gain → đo lại
6. Xuất WAV 48 kHz, sau đó mới nén
```

**Cấm:** nén (compressor/limiter) trước khi trộn xong bed — sẽ không bao giờ cân bằng được.

---

## 6. Lỗi tiếng thường gặp

| Triệu chứng | Nguyên nhân | Sửa |
|---|---|---|
| Nghe "nhỏ" trên điện thoại | master dưới −16 LUFS | đưa lên −14 |
| Vỡ tiếng ở đoạn to | true peak > −1 | hạ gain, không dùng limiter bừa |
| Lời bị "đục" | bed quá to hoặc bed có lời | hạ 3 dB, đổi nhạc không lời |
| Chuyển ngôi không rõ | thiếu tiếng cắt / thiếu khoảng lặng | thêm whoosh 0.2 s + 0.3 s lặng |
| Twist không "đứng" | không có khoảng tắt nhạc trước twist | thêm 0.4–0.6 s im |
| Giọng đọc đều đều | không có quãng nghỉ trước câu quan trọng | chèn 0.25–0.5 s trước câu twist |
| Tiếng vật ở twist khác cảnh gieo | dùng 2 file khác nhau | dùng đúng 1 file, cắt từ cảnh gieo |

---

## 7. Nếu người dùng không có micro / không muốn đọc

Ba lựa chọn, theo thứ tự khuyến nghị:
1. **Thu giọng bằng điện thoại** (ghi âm sẵn có), trong phòng có nhiều đồ đạc (giảm vang), cách miệng 20 cm.
   Chất lượng đủ cho short — quan trọng là **nội dung và nhịp**, không phải micro.
2. **Giọng AI** (TTS) — chọn **một** giọng cho cả video, xuất WAV; cẩn thận dấu câu vì TTS tiếng Việt hay
   đọc sai số và tên riêng. Nghe lại 100 % trước khi dựng.
3. **Không lời kể** — chỉ dùng phụ đề + nhạc + SFX. Đây là thể loại riêng; **không** khuyến nghị cho người mới
   vì mất đi chính cái làm nên "kể chuyện".

> Dù chọn cách nào: **một giọng, một lần thu, một track.** Đừng ghép nhiều nguồn.
