# HÌNH ẢNH — BỐ CỤC 9:16 VÀ CHUYỂN ĐỘNG 2.5D

> Video hoạt hình làm từ ảnh AI sinh có một bệnh chung: **ảnh đẹp, phim chết** — vì mọi khung đều đứng yên
> hoặc chỉ zoom đều nhau. Tệp này chữa đúng bệnh đó bằng 4 công thức chuyển động rẻ và một luật nhịp cắt.

---

## 1. Khung 9:16 — ba vùng

```
┌─────────────────┐  ← mép trên 8 %: để trống hoặc bầu trời (UI YouTube che)
│                 │
│   VÙNG HÌNH     │  ← 8–62 %: chủ thể + hành động. Một ý.
│                 │
├─────────────────┤  ← 62–78 %: VÙNG PHỤ ĐỀ. Chủ thể không được nằm ở đây.
│  [ phụ đề ]     │
├─────────────────┤
│                 │  ← 78–100 %: tay/đồ vật/đường dẫn mắt (UI Shorts che ~12 % đáy)
└─────────────────┘
```

**Ba hệ quả bắt buộc:**
1. Chủ thể **không** đặt ở 62–78 % chiều cao — phụ đề sẽ che.
2. Mép dưới 12 % **không** đặt thông tin quan trọng.
3. Mỗi ảnh phải có **một khoảng trống** (trời, tường, tối) để đặt phụ đề — nếu ảnh kín đặc, phụ đề sẽ vô hình.

---

## 2. Cỡ cảnh (dùng đúng tên, đừng nói "cảnh gần/cảnh xa")

| Ký hiệu | Tên | Thấy gì | Dùng cho | Nhịp điệu |
|---|---|---|---|---|
| `WS` | toàn cảnh | bối cảnh + nhân vật nhỏ | mở đầu, đặt luật của thế giới | chậm |
| `FS` | toàn thân | nhân vật + một phần bối cảnh | hành động, đi lại | vừa |
| `MS` | trung cảnh | từ thắt lưng lên | đối thoại, quan sát | vừa |
| `CU` | cận cảnh | mặt | cảm xúc, phát hiện | nhanh |
| `ECU` | đặc tả | mắt / bàn tay / vật | twist, chi tiết gieo–gặt | giữ lâu |
| `OTS` | qua vai | vai người trước + mặt người sau | hồi hộp, "có ai đó" | vừa |
| `POV` | góc nhìn nhân vật | như mắt nhân vật | **chỉ dùng ở ngôi 1** | vừa |

**Luật cỡ cảnh:** không dùng 2 cảnh liên tiếp **cùng cỡ + cùng góc**. Nếu buộc phải giống, đổi cỡ (MS→CU) hoặc
đổi hướng nhìn (trái→phải).

---

## 3. Bốn công thức chuyển động (đây là phần làm video "sống")

| Tên | Cách làm trong app dựng | Thông số | Dùng cho |
|---|---|---|---|
| **push** | phóng to chậm trên ảnh | 100 % → **104–108 %** trong suốt cảnh, tuyến tính | mọi cảnh tĩnh; tăng dần khi căng |
| **parallax 2.5D** | tách 3 lớp (nền / giữa / chủ thể), dịch ngang với tốc độ khác nhau | lớp sau **0.2×**, giữa **0.6×**, chủ thể **1.0×** | cảnh WS/FS, mở đầu |
| **drift** | dịch ngang hoặc dọc rất chậm | **2–3 px/giây** ở 1080 px chiều rộng | cảnh dài, lúc lời kể đang dẫn |
| **rack** | làm mờ lớp trước, nét lớp sau (hoặc ngược lại) | 0.4–0.8 s, một lần | twist, phát hiện |

**Bốn thứ cấm:**
- Zoom **và** pan cùng lúc trong một cảnh (rẻ tiền, chóng mặt).
- Zoom nhanh (whip) trên ảnh tĩnh — hoạt hình không có chuyển động nội tại để "đỡ" cú whip.
- Xoay ảnh (rotate) quá 1°.
- Rung lắc giả (camera shake) — chỉ dùng nếu có tiếng nổ/va chạm.

---

## 4. Nhịp cắt

| Luật | Số | Ghi chú |
|---|---|---|
| Độ dài cảnh trung bình | **2.5–4 s** cho 60 s (12–20 cảnh) | ngắn hơn thì mệt, dài hơn thì chết |
| Cú cắt cứng | **1 mỗi 5–7 s** | phần còn lại là chuyển động trong cảnh |
| Cảnh đứng yên | **≤ 15 %** | nếu ảnh không có gì để push, đổi ảnh |
| Khung twist | **giữ 1.5–2 s**, không cắt | người xem phải kịp đọc hình |
| Khung cuối | giữ ≥ 2 s, nhạc tắt dần | cho nút "đăng ký" không đè lên |

**Cắt ở đâu:** cắt ở **ranh giới câu** hoặc ở **từ nhấn** — không bao giờ cắt giữa cụm từ.

---

## 5. Ánh sáng và màu (3 luật đủ dùng)

1. **Một nguồn sáng chính** trong mỗi ảnh. Nguồn phụ chỉ để tách chủ thể khỏi nền.
2. **Bảng màu 4 màu** cho cả video: 1 màu nền, 1 màu chủ thể, 1 màu "nguy hiểm" (chỉ dùng cho vật/người gây sợ),
   1 màu "an toàn" (chỉ dùng ở cảnh kết). Màu nguy hiểm **không** được xuất hiện trước nhịp 5.
3. **Độ tương phản tăng dần**: cảnh 1–4 sáng đều → nhịp 6 tối dần → twist tối nhất → câu kết sáng lại **một chút**
   (đây là "kết ấm" bằng hình, không cần lời).

---

## 6. Nhất quán hình: 5 thứ phải khoá

| Khoá | Cách làm |
|---|---|
| Style | một câu style cố định ở **cuối** mọi prompt ("2D flat illustration, thick outlines, muted palette, no text") |
| Nhân vật | character token y nguyên (xem `04_NHAN-VAT.md`) |
| Bảng màu | 4 màu, ghi hex/nhãn trong `character-bible.md` |
| Bối cảnh | mỗi bối cảnh có **một ảnh tham chiếu** dùng lại làm reference cho các ảnh sau |
| Khung | cùng tỉ lệ 9:16, cùng độ phân giải (1080×1920) |

**Không bao giờ** để chữ trong ảnh do AI sinh (chữ sẽ sai chính tả và sai font). Chữ chỉ đặt ở khâu dựng.

---

## 7. Bảng lỗi hình → cách sửa

| Triệu chứng | Nguyên nhân | Sửa |
|---|---|---|
| Slideshow | mọi cảnh `static` hoặc zoom đều nhau | đổi sang push/parallax; xem §3 |
| Người xem không hiểu twist | twist bị lời kể hộ, hoặc khung twist quá ngắn | dựng khung twist 1.5 s, bỏ câu giải thích |
| Mặt nhân vật trôi | prompt mỗi ảnh một khác | dán token y nguyên + dùng ảnh tham chiếu |
| Ảnh đẹp nhưng không liên quan truyện | chọn ảnh theo "thích" thay vì theo `why:` | mỗi cảnh phải trả lời "cảnh này làm gì cho truyện" |
| Phụ đề khó đọc | chữ đè lên vùng sáng/chi tiết | thêm viền tối 3–4 px + bóng, hoặc chừa vùng trống khi sinh ảnh |
| Cảm giác "AI" | ảnh quá nét, quá nhiều chi tiết, đối xứng hoàn hảo | thêm hạt (grain) nhẹ, làm lệch bố cục, bớt chi tiết nền |

---

## 8. Checklist hình (trước khi dựng)

- [ ] Mỗi cảnh có `size` và `motion` trong shot list
- [ ] ≤ 15 % cảnh `static`
- [ ] Không có 2 cảnh liên tiếp cùng cỡ + cùng hướng
- [ ] Mỗi ảnh có vùng trống cho phụ đề
- [ ] Không ảnh nào có chữ
- [ ] Style suffix giống nhau ở **mọi** prompt ảnh
- [ ] Khung twist giữ ≥ 1.5 s
- [ ] Cảnh cuối giữ ≥ 2 s
