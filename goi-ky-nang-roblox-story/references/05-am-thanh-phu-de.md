# ÂM THANH & PHỤ ĐỀ

---

## 1. Lời kể

| Chỉ số | Chuẩn | Cách đo |
|---|---|---|
| Nhịp đọc | 188 từ/phút (tiếng Anh) [KỂ]; **tiếng Việt: đo từ/phút trên WAV của bạn** | đếm từ ÷ thời lượng |
| Khoảng lặng trung vị | **≤ 0,36 s** [KỂ] | đếm khoảng lặng > 0,15 s |
| Khoảng lặng dài nhất | ≤ 1,0 s (trừ chỗ cố ý tạo khoảng thở) | như trên |
| Tổng thời gian lặng | ≤ 8% thời lượng | như trên |
| Đỉnh (peak) | không chạm trần số; không bị cắt (clipping) | kiểm biên độ |
| Nhiễu nền | không nghe thấy khi nghe bằng tai nghe | nghe |

**Nếu khoảng lặng quá dài** (lỗi thường gặp của giọng TTS): cắt **chỉ phần lặng**, giữ nguyên tốc độ nói,
rồi căn giờ lại toàn bộ. Không kéo giãn hay nén thời gian nói — nó làm giọng méo.

**Chọn giọng:** ưu tiên giọng tự nhiên (dịch vụ trả phí) nếu có; giọng miễn phí thường có giới hạn số ký tự
mỗi tuần và nhịp nghỉ dài hơn — nếu dùng, phải chạy bước cắt lặng ở trên. Dù dùng gì, **quyền sử dụng là của bạn**;
ghi rõ nguồn giọng trong báo cáo bàn giao.

**Không bao giờ tự đổi giọng của người dùng** sang giọng tổng hợp mà không hỏi. Nếu chỉ cần thử, nói rõ là bản thử.

---

## 2. Căn giờ: một nguồn sự thật

Mọi thứ phụ thuộc thời gian — phụ đề, khẩu hình, mốc cắt, thay đổi nét mặt, tiếng động — đều phải sinh từ
**một** danh sách từ kèm mốc thời gian (`words.json`) của **đúng file WAV đã duyệt**.

```
WAV đã duyệt  →  căn giờ  →  words.json  →  ┬→  phụ đề
                                            ├→  khẩu hình
                                            ├→  mốc cắt cảnh (cue_word)
                                            └→  neo tiếng động / nét mặt
```
Nếu WAV đổi (thu lại, cắt lặng, đổi giọng) → **căn giờ lại và dựng lại phụ đề**, không sửa tay từng dòng.

---

## 3. Phụ đề

| Luật | Chi tiết |
|---|---|
| Nguồn | từ `words.json`, **không** từ nhận dạng tự động |
| Độ dài dòng | ≤ 7 từ, chia theo cụm có nghĩa (không chia theo số ký tự) |
| Vị trí | đáy khung, trên vùng an toàn; **không bao giờ đè mặt** |
| Đồng bộ | lệch mỗi dòng ≤ 0,15 s so với tiếng |
| Chính tả | đúng dấu tiếng Việt, đúng tên riêng, không dòng mồ côi |
| Kiểu chữ | đậm, viền/tối nền để đọc được trên nền sáng; cỡ đủ đọc trên màn hình 6 inch |
| Từ nhấn | có thể in hoa **một** từ mỗi cảnh cho từ tượng thanh hoặc từ chốt; không lạm dụng |
| Câu hỏi tu từ | giữ nguyên dấu; không thêm dấu chấm than nếu kịch bản không có |

**Kiểm cuối:** đọc toàn bộ phụ đề một lượt, không xem hình. Nếu đọc thành một câu chuyện mạch lạc và đúng
chính tả thì đạt.

---

## 4. Nhạc

- Đặt **–7 dB dưới giọng**. Không có ngoại lệ "nhạc hay quá nên to hơn".
- Vào sau 2–4 giây đầu (để câu mở đầu trần, sạch).
- **Cắt nhạc** ở cú ngoặt và ở câu chốt — khoảng lặng đột ngột đắt hơn mọi tiếng riser.
- Lặp vòng hoặc cắt cho vừa độ dài; không fade dài ở cuối, cắt theo nhịp.
- Nếu người dùng đưa file nhạc từ video, tách audio trước rồi dùng; **quyền sử dụng là của người dùng** —
  nói rõ điều này khi giao.

---

## 5. Tiếng động — hai loại, đừng trộn

### 5.1. Tiếng "dấu câu" (nhịp dựng)
Bộ tối thiểu và cách dùng:

| Tiếng | Dùng ở đâu | Tần suất |
|---|---|---|
| **pop / click** | vật xuất hiện, chữ hiện, một ý mới | nhiều, nhẹ |
| **whoosh** | chuyển cảnh nhanh, lia máy, cắt cảnh | mỗi cú cắt lớn |
| **riser** | trước một phát hiện; kết thúc **đúng** lúc lộ ra (độ dài riser = khoảng dẫn) | 2–4 lần/phim |
| **riser sợ** | trước tai hoạ | 1 lần |
| **transition** | đổi địa điểm hoặc đổi thời gian | mỗi lần đổi |
| **shutter** | ảnh chụp, khoảnh khắc đóng băng | khi có |
| **clock tick** | chờ đợi, căng thẳng | thưa |
| **money / kim loại** | tiền, vàng, kim loại | khi có |
| **loading** | khoảng chờ có chủ đích | hiếm |

Nguyên tắc: tiếng dấu câu **đánh dấu một sự kiện trong hình**, không rải đều theo nhịp đều đặn.

### 5.2. Tiếng của thế giới truyện
Đặt theo **quy tắc vật thể trên hình**, không đặt tay từng cảnh:

| Trên hình có | Thì có tiếng |
|---|---|
| mưa / tuyết rơi | nền mưa (lặp), lộp bộp |
| lửa, nến, đuốc | nền lửa, lách tách |
| sấm chớp | sấm sau chớp 0,3–0,8 s |
| đám đông | nền nói chuyện, xa gần |
| bước chân | tiếng bước, khớp tốc độ đi |
| cửa | cót két, đóng sầm |
| nước | nhỏ giọt, chảy, bắn |
| vật xuất hiện | tiếng của vật đó, đúng lúc nó hiện |

Nếu thiếu tiếng cho một vật quan trọng: ghi vào danh sách cần bổ sung, **xin phép trước khi tải**, và kiểm tên
file sau khi tải (đừng đoán nội dung âm thanh mà không nghe — nếu không nghe được thì nhờ người dùng xác nhận).

### 5.3. Mật độ
- Cảnh > 1,5 s: **≥ 1 lớp tiếng** (nền hoặc dấu câu).
- Cảnh có va chạm: thêm **1 tiếng điểm** đúng khung va chạm.
- Không có cảnh nào im hoàn toàn, trừ khi im là ý đồ (trước câu chốt) — và khi đó nên im **có chủ đích 1–2 giây**.

---

## 6. Trộn

| Lớp | Mức |
|---|---|
| Giọng | 0 dB (chuẩn) |
| Nhạc | –7 dB |
| Tiếng thế giới (nền) | –14 đến –20 dB |
| Tiếng dấu câu | –6 đến –10 dB (điểm), không lấn giọng |
| Giới hạn cuối | không vượt trần; nén nhẹ nếu đỉnh vượt |

**Bạn không nghe được mix.** Vì vậy: ghi rõ từng lớp ở đâu, và **nhờ người dùng nghe**. Không khẳng định
"mix đã cân" khi chưa có ai nghe.

---

## 7. Kiểm cuối về âm thanh

- [ ] Nghe trên **loa điện thoại** (điều kiện thật của khán giả).
- [ ] Giọng không bị nhạc lấn ở bất kỳ đoạn nào.
- [ ] Không có khoảng lặng chết > 1 s ngoài chỗ cố ý.
- [ ] Mọi va chạm lớn đều có tiếng điểm.
- [ ] Tiếng nền không bị cắt cụt ở mốc cảnh.
- [ ] Phụ đề và tiếng khớp (kiểm 5 dòng ngẫu nhiên).
- [ ] Tiếng kết thúc sau hình (hoặc cùng lúc), không cắt trước khi hình hết.
