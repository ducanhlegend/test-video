# MỘT TRANG — MỌI THỨ CẦN NHỚ

## 1. Mười luật cứng

1. **45–90 giây** (mặc định 60).
2. **Luật 1 câu ≤ 12 từ**, nói trước **giây 10**; câu cuối gọi lại luật đó.
3. **Twist nhìn thấy trong MỘT hình.**
4. **Tối đa 2 lần chuyển ngôi kể**; mỗi lần có **cầu nối** (câu + cắt + tiếng).
5. **Người kể không biết nhiều hơn ngôi cho phép.**
6. **Một cảnh = một ý.**
7. **Mỗi cảnh có `why:`.**
8. **Mỗi nhân vật một character token**, dán y nguyên vào mọi prompt.
9. **Một giọng kể; bed 10–15 dB dưới giọng; master −14 LUFS / −1 dBTP; phụ đề 1–3 từ, ≤ 2 dòng.**
10. **Không chép** cốt truyện, thoại, nhân vật, thiết kế của ai.

## 2. Những con số duy nhất cần thuộc

| Việc | Số | Nhãn |
|---|---|---|
| Quỹ từ cho 60 s | **150–185 từ** (≈2.5 từ/giây) | `[SOẠN]` — đo lại theo giọng bạn |
| Nhịp đọc khi kể | 2.2–3.0 từ/giây (tiếng Việt) | `[SOẠN]` |
| Khoảng lặng trung vị | ≤ 0.4 s | `[SOẠN]` |
| Số lần chuyển ngôi | ≤ 2 / 90 s | `[SOẠN]` (kỹ thuật, không phải số đo kênh) |
| Câu dài nhất | ≤ 25 từ | `[SOẠN]` |
| Cảnh đứng yên | ≤ 15 % tổng số cảnh | `[SOẠN]` |
| Cú cắt cứng | 1 mỗi 5–7 s | `[SOẠN]` |
| Số cảnh cho 60 s | 12–20 | `[SOẠN]` |
| Bối cảnh / nhân vật / đạo cụ chính | ≤ 2 / ≤ 3 / 1 | ngân sách sản xuất |
| Bed nhạc | 10–15 dB dưới giọng | `[SOẠN]` |
| Master | **−14 LUFS, TP ≤ −1 dBTP** | chuẩn phát hành |
| Phụ đề | 1–3 từ/khung, ~70 % chiều cao, đậm trắng viền tối | `[SOẠN]` |

## 3. Năm lần kiểm (không được bỏ)

| # | Kiểm gì | Bằng gì |
|---|---|---|
| 1 | Truyện: luật ≤ 12 từ + twist 1 hình + cái giá + câu kết | đọc to, đếm từ |
| 2 | Giọng kể: chuỗi ngôi + số lần chuyển + đại từ | `tools/script_stats.py` |
| 3 | Thời lượng: từ ÷ nhịp đọc so với đích | `tools/script_stats.py --seconds` |
| 4 | Shot list: đủ **9 nhịp**, đủ `why`, ≤15 % đứng yên, caption ≤ 3 từ | `tools/shotlist_check.py` |
| 5 | Tiếng: −14 LUFS, TP ≤ −1 | `tools/loudness.py` |

## 4. Bốn đường biên dễ sập (giống hệt gói Roblox, cùng một loại lỗi)

1. **Luật đổi, tool không đổi** → đọc `references/06_CONG-KIEM.md` mỗi lần, đừng tin trí nhớ.
2. **Tool chạy trên "đường đi thường"** → luôn thử đầu vào xấu: script 20 từ, shot list trống, wav im lặng.
3. **Máy tác giả ≠ máy người dùng** → mọi tool ở đây là **Python thuần**; không cần cài gì (trừ khi bạn tự chọn).
4. **Nguồn bị nén/mất** → giữ file WAV gốc của lời kể; đừng dựng trên mp3.

## 5. Thang độ tin cậy (dùng y như gói Roblox)

| Nhãn | Nghĩa | Cách xử |
|---|---|---|
| `[ĐO-N]` | đo trên N video của người khác, có cách đếm | tin, nhưng chỉ cho đúng kênh/phong cách đó |
| `[ĐO-T]` | đo trên chính video của bạn | tin về kỹ thuật |
| `[SOẠN]` | luật đúc kết / mặc định soạn ra, **không** có phép đo kèm | dùng làm khởi điểm, đo lại khi cần |
| `[QUY ĐỔI]` | tính ra từ dữ liệu khác | đúng số học, sai số do quy đổi |
| `[SUY LUẬN]` | suy ra, chưa đo | chỉ để khởi đầu |

**Gói này có đúng một chỗ `[ĐO-N]`:** phần nhịp điệu/twist/gieo–gặt kế thừa từ phân tích short Roblox
(61 short, 4 kênh). Tất cả con số về hoạt hình là `[SOẠN]`. Nói đúng như vậy khi bạn trình cho người dùng.

## 6. Không chép — kiểm thế nào

- Không dùng cốt truyện, tên nhân vật, thoại, thiết kế của kênh khác. **Cấu trúc** và **nhịp** thì dùng được.
- Trước khi chốt: gõ 6–8 từ khoá của truyện bạn vào công cụ tìm kiếm + "short". Nếu có video gần giống → đổi twist.
- Nếu người dùng đưa một truyện có thật: xác minh được thì ghi rõ nguồn; không xác minh được thì đổi thành hư cấu.
- Nhân vật do AI thiết kế: **không** đặt tên trùng nhân vật nổi tiếng đang được bảo hộ.
