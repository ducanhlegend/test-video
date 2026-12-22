# GIAO THỨC BÀN GIAO — để phiên sau tiếp tục đúng chỗ

Mục tiêu: một cuộc trò chuyện mới (với tôi, với AI khác, hoặc với AI nối trực tiếp vào công cụ dựng cảnh)
phải tiếp tục được **mà không phải kể lại từ đầu, và không phải dựng lại thứ đã duyệt**.

---

## 1. Nguyên tắc

1. **Một tệp digest là nguồn sự thật**, không phải ký ức của AI. Trí nhớ phiên không tồn tại.
2. **Trạng thái > mô tả.** Ghi "đang ở bước 5, đã duyệt shot card 01a–14c, chờ quay cảnh 15" —
   không ghi "đang làm dở phần giữa".
3. **Đường dẫn thật.** Mỗi tệp quan trọng phải có đường dẫn hoặc ID. Không có đường dẫn = không tồn tại.
4. **Nói rõ cái gì đã kiểm, cái gì chưa.** Đây là thứ hay bị làm mất nhất khi chuyển phiên, và là thứ gây
   sai nhiều nhất.
5. **Không mang theo bí mật.** Không đưa mật khẩu, token, khoá API vào digest.

---

## 2. Mẫu digest (điền vào `templates/du-an-digest.md`)

Các mục bắt buộc:
- Tên dự án, phong cách, thời lượng mục tiêu, nền tảng, tỷ lệ.
- **Đang ở bước nào** trong 9 bước; bước nào đã qua cổng duyệt và ai duyệt.
- Kịch bản: đường dẫn, số từ, số câu, từ/phút đo được, câu chốt ở đâu.
- Giọng đọc: đường dẫn WAV, thời lượng, `words.json`, các số đo (lặng trung vị, từ/phút).
- Nhân vật: bảng chiều cao/màu/loại đầu.
- Bối cảnh: danh sách + trạng thái (đã dựng / đã kiểm / còn thiếu).
- Shot card: đường dẫn, số cảnh đã duyệt, số cảnh đã quay.
- Lỗi đang mở: trích từ sổ lỗi, có số hiệu.
- Việc tiếp theo: **một** việc, cụ thể, làm được trong một phiên.
- Cái gì **không** được làm (ví dụ: "không dựng lại cảnh 1–6", "không đổi giọng đọc").

---

## 3. Câu gợi ý để mở phiên mới

> "Đọc `SKILL.md` và `references/00-mot-trang.md` trong gói này. Đây là digest dự án của tôi: (dán).
> Đừng làm lại các bước đã qua cổng. Hỏi tôi **tối đa 3 câu** nếu có gì mâu thuẫn, rồi làm đúng một việc
> tiếp theo. Nếu bạn không xem/đo được thứ gì, nói thẳng là chưa xem."

Với AI nối trực tiếp vào công cụ dựng cảnh, thêm:
> "Trước khi sửa bất cứ thứ gì trong cảnh, hãy liệt kê hiện trạng và hỏi tôi xác nhận. Không xoá, không ghi đè,
> không đổi quyền, không tải tài nguyên khi chưa hỏi."

---

## 4. Ba câu hỏi mà AI mới **phải** hỏi (và chỉ ba)

1. **Hiện trạng thật** có khớp digest không? (một câu trả lời ngắn: "khớp" / "khác ở chỗ …")
2. **Việc tiếp theo** là gì, và nó có cần duyệt trước không?
3. Có **giới hạn** nào mới (dung lượng, thời gian, quyền, tài nguyên) mà tôi cần biết?

Mọi thứ khác: tự quyết và **nói rõ đó là giả định**.

---

## 5. Cấu trúc thư mục dự án đề xuất

```
<du-an>/
  digest.md                  ← nguồn sự thật (mục 2)
  script.txt                 ← kịch bản đã duyệt
  audio/
    narration.wav            ← bản thu đã duyệt
    words.json               ← căn giờ (nguồn cho phụ đề + khẩu hình + mốc cắt)
  cast.md                    ← bảng nhân vật
  sets.md                    ← danh sách bối cảnh + trạng thái
  shotcard.csv               ← shot card đã duyệt
  out/
    board.jpg                ← bảng khung để duyệt
    final.mp4
  qa/
    report.md                ← báo cáo QA + số đo
```

`cast.md`, `sets.md`, `shotcard.csv` là **dữ liệu**, không phải văn xuôi. Chúng phải đọc được bằng máy
để phiên sau dùng lại, và để so sánh giữa các video.

---

## 6. Nhật ký phiên (ngắn, ở cuối digest)

| Ngày | Đã làm | Đã duyệt | Còn mở | Ghi chú |
|---|---|---|---|---|
|  |  |  |  |  |

Ba dòng gần nhất là đủ. Mục đích: người đọc biết **cái gì vừa thay đổi**, không cần đọc toàn bộ lịch sử.

---

## 7. Điều tuyệt đối không làm khi bàn giao

- Không nói "đã xong" khi chưa có tệp và chưa kiểm.
- Không ghi "chắc là ổn" thay cho số đo.
- Không để digest trỏ tới tệp không tồn tại (kiểm đường dẫn trước khi giao).
- Không đổi tên tệp đã được digest tham chiếu mà không cập nhật digest.
- Không giao một phiên bản "mới nhất" mà không nói nó khác bản trước ở đâu.
