# QA & ĐO LƯỜNG — cây thước và cách chấm trung thực

> Nguyên tắc gốc: **đừng chỉ đo video mẫu. Đo video của mình bằng đúng cách đó. Chỗ nào khác nhau, đó là
> danh sách việc cần sửa.** Đây là kỹ năng quan trọng nhất trong toàn bộ tài liệu này.

---

## 1. Đo cái gì (bộ tối thiểu)

| # | Chỉ số | Cách tính | Ngưỡng |
|---|---|---|---|
| 1 | Độ dài cảnh | phát hiện cắt bằng khác biệt khung; đếm khung giữa hai cắt | TB 1,4–1,6 s · p95 < 4 s |
| 2 | % cảnh có máy quay chuyển động | với mỗi cảnh, đo chuyển động nền (không tính chủ thể) giữa khung đầu và khung cuối | ≥ 90% (mục tiêu 93–96%) |
| 3 | Mức "sống" của khung | trung bình khác biệt giữa 2 khung liền nhau | so với bản mẫu (bản mẫu ~9–10 theo thang riêng) |
| 4 | Khung lặp | đếm bộ 3 khung liên tiếp giống nhau | **0** |
| 5 | Khung màu lạ / vật đánh dấu | đếm pixel trong dải magenta, hoặc màu không có trong bảng màu cảnh | **0** |
| 6 | Vị trí mắt | phát hiện vùng mặt/da, tính % chiều cao khung từ mép trên | 38–43% |
| 7 | Góc nghiêng | góc của đường chân trời/đường thẳng đứng trong khung | khớp `roll` trong shot card, lệch ≤ 0,5° |
| 8 | Mật độ chi tiết | tỷ lệ pixel cạnh (Sobel nhẹ) | so với bản mẫu; thường ≥ 13% |
| 9 | Nhịp đọc | từ/phút từ WAV; khoảng lặng trung vị, dài nhất | từ/phút ≈ chuẩn của bạn; lặng trung vị ≤ 0,36 s |
| 10 | Cung sáng–tối | độ sáng/độ ấm trung bình theo 3 đoạn phim | ấm dần có kiểm soát; không tăng quá ~1,7 lần giữa đầu và cuối |
| 11 | Vị trí phụ đề | % chiều cao của đường đáy phụ đề | ~71% (không đè mặt) |
| 12 | Đồng bộ | lệch giữa mốc cảnh/phụ đề và từ tương ứng | ≤ 0,15 s |

**Bản mẫu phải được đo bằng đúng bộ này.** Không có hồ sơ bản mẫu thì mọi so sánh chỉ là cảm tính — hãy nói rõ
điều đó trong báo cáo.

---

## 2. Thang điểm nhìn (10 mục, mỗi mục 0–10)

Chấm bằng mắt, trên **bảng khung hình** (mỗi cảnh một khung), đặt cạnh bảng khung của bản mẫu.

| # | Mục | Câu hỏi | 10 điểm trông thế nào |
|---|---|---|---|
| 1 | Tạo hình nhân vật | khối rõ, màu phẳng, mặt vẽ, siloet đọc được? | mỗi nhân vật nhận ra ngay từ khung nhỏ |
| 2 | Thế giới | bề mặt có kết cấu, có sương, có chiều sâu? | nền có ba lớp rõ (tiền cảnh, chủ thể, hậu cảnh) |
| 3 | Cỡ cảnh | tỷ lệ trung/cận/rộng giống bản mẫu? | không có cảnh nào "lửng lơ" |
| 4 | Góc & độ cao máy | ngang mắt người; cao cho bản đồ/đám đông; thấp chỉ cho mối đe doạ? | góc nào cũng có lý do |
| 5 | Chuyển động máy | push-in đều; giật chỉ ở câu chốt; rung chỉ ở va chạm? | cảm giác "máy đang sống" |
| 6 | Dàn cảnh | khung đầy (người, vật, nền) mà chủ thể vẫn rõ? | không có khung trống |
| 7 | Ánh sáng & màu | đúng cảm xúc từng đoạn; mặt luôn đọc được? | đêm vẫn thấy mắt |
| 8 | Hiệu ứng | mưa/lửa/tuyết đọc đúng, không bùng trắng? | hiệu ứng phục vụ hình, không phải pháo hoa |
| 9 | Nét mặt & phụ đề | nét mặt đổi theo lời; phụ đề không đè mặt? | đọc được cảm xúc mà không cần nghe |
| 10 | Tổng thể | có ra cùng một series với bản mẫu? | không cần nói cũng nhận ra cùng "nhà sản xuất" |

**Điểm nhìn = tổng 10 mục (0–100).**

---

## 3. Cách tính điểm cuối, và cách không tự lừa mình

```
Điểm cuối = 0,7 × điểm đo (từ bộ 12 chỉ số, chuẩn hoá 0–100)
          + 0,3 × điểm nhìn (thang 10 mục)
```
- **Mục tiêu của dự án là 85.** Khi đạt, hãy nói rõ để người dùng quyết định có tắt vòng tự cải thiện hay không.
- **Điểm đo cao + điểm nhìn thấp = đang bị "game" con số.** Tin bảng khung hình, không tin điểm.
- **Hai người chấm (hoặc hai lần chấm) lệch nhau ±4 điểm** trên cùng bộ ảnh. Đừng đọc chênh lệch 2 điểm
  như một sự thật; hãy so từng mục.
- Nhịp đọc và khoảng lặng chiếm ~10 điểm và **phụ thuộc bản thu của người dùng**, không phụ thuộc người dựng — nói rõ.

---

## 4. Quy trình QA ba lớp

### Lớp 1 — trước khi duyệt bảng phân cảnh
- Chấm điểm nhìn trên bảng khung (mỗi cảnh 1 khung) + điểm đo màu/chi tiết.
- So từng cảnh với bản mẫu: cỡ cảnh, độ đầy của khung, hướng sáng.
- Kiểm riêng các cảnh có **chuyển động**: render thêm khung ở ~15% và ~85% của cảnh đó và xem cả hai.
  Một khung duy nhất không thể chứng minh chuyển động đúng.

### Lớp 2 — trước khi giao bản cắt
- Chạy bộ đo (mục 1) trên file thật.
- Chạy checklist đặc tả (`01-dac-ta-yeu-cau.md`).
- Quét toàn phim: khung lặp, khung màu lạ, giao diện, vật quay lưng.

### Lớp 3 — "mắt mới"
- Nếu có thể, nhờ một người/agent **không biết mình mong đợi gì** chấm 10 mục trên bảng khung hình,
  kèm một câu bằng chứng cho mỗi mục và ba thay đổi đưa video gần bản mẫu nhất.
- Nếu không có, tự chấm nhưng **nói rõ là tự chấm**.

---

## 5. Mẫu báo cáo QA (dán vào báo cáo bàn giao)

```md
# QA — <tên dự án> — <ngày>

## Số đo
| Chỉ số | Bản mẫu | Bản này | Đạt? |
|---|---|---|---|
| Cảnh TB |  |  |  |
| p95 độ dài cảnh |  |  |  |
| % cảnh động |  |  |  |
| Khung lặp |  |  |  |
| Khung màu lạ |  |  |  |
| Vị trí mắt |  |  |  |
| Lệch góc nghiêng |  |  |  |
| Mật độ chi tiết |  |  |  |
| Từ/phút |  |  |  |
| Lặng trung vị |  |  |  |

## Điểm nhìn (0–10 mỗi mục)
1 tạo hình __ · 2 thế giới __ · 3 cỡ cảnh __ · 4 góc máy __ · 5 chuyển động __
6 dàn cảnh __ · 7 ánh sáng __ · 8 hiệu ứng __ · 9 mặt & phụ đề __ · 10 tổng thể __
→ tổng __/100 (người chấm: tự chấm / mắt mới)

## Điểm cuối
0,7 × ___ + 0,3 × ___ = ___

## Ba thay đổi đưa video gần bản mẫu nhất
1.
2.
3.

## Chưa kiểm
-
```

---

## 6. Vòng tự cải thiện (sau mỗi video)

1. Ghi báo cáo QA vào thư mục dự án.
2. Cập nhật `06-so-loi.md`: thêm lỗi mới **kèm cách phát hiện**; chuyển lỗi đã xử lý ở gốc xuống mục cuối.
3. Nếu một bài học là **mặc định sai** (ánh sáng, cỡ cảnh, cỡ chữ phụ đề, tốc độ đi): sửa ở gốc, render lại
   đúng một khung để xác nhận nó đẹp hơn, rồi ghi "đã đưa vào gốc".
4. Tối đa **5 bài học mới** mỗi video. Nhiều hơn thì không ai nhớ, và vòng cải thiện thành nghĩa trang.
5. Nói với người dùng: điểm, so với video trước, và ba thay đổi lớn nhất.
