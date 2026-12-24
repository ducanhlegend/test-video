# CHARACTER BIBLE — khoá hình cho cả video

> Điền **một lần**, dùng cho **mọi** prompt ảnh. Nếu phải sửa, sửa ở đây rồi dán lại — đừng sửa lẻ trong prompt.

---

## 0. Khoá chung (bắt buộc, giống nhau ở mọi ảnh)

```
STYLE SUFFIX: 2D flat illustration, thick outlines, muted palette (nâu đất #6B4F3A,
xanh rêu #4A5D3A, vàng nghệ #C9A227, đen #14110F), soft grain, no text, no watermark.
KHUNG: 9:16, 1080x1920. Chủ thể nằm trong 8-62 % chiều cao.
CẤM: chữ, watermark, chữ ký, nhiều hơn 1 nguồn sáng chính, bố cục đối xứng hoàn hảo.
```

**Bảng 4 màu (ghi hex, không ghi tên màu):**

| Vai | Màu | Hex | Chỉ dùng ở |
|---|---|---|---|
| Nền | nâu đất | `#6B4F3A` | mọi cảnh |
| Chủ thể | xanh rêu | `#4A5D3A` | trang phục nhân vật chính |
| Nguy hiểm | đỏ gạch | `#8C2F1B` | **từ nhịp 6 trở đi** |
| An toàn | vàng nghệ | `#C9A227` | chỉ cảnh cuối |

---

## 1. Nhân vật chính — `<TÊN>`

| Ô | Nội dung |
|---|---|
| Tên | Linh |
| Vai | người kể (ngôi 1 từ nhịp 6) |
| Tuổi + giới | 22, nữ |
| 3 chi tiết nhìn thấy | tóc ngắn ngang tai · áo thun trắng · nốt ruồi nhỏ dưới đuôi mắt trái |
| Trang phục | áo thun trắng, quần ngủ xám, chân đất (không đổi suốt video) |
| Bí mật / thiếu hụt | sợ gương từ nhỏ, không nói với ai |
| Giọng | kể thì thầm, ngắt ở cuối câu |
| Bóng đen (silhouette) | tóc ngắn + vai gầy → nhận ra ngay |

**CHARACTER TOKEN (dán y nguyên):**
```
[TOKEN-Linh] Linh — nữ 22 tuổi, tóc đen ngắn ngang tai, áo thun trắng rộng, quần ngủ xám,
chân đất, nốt ruồi nhỏ dưới đuôi mắt trái, vai gầy, dáng đứng hơi thu người.
2D flat illustration, thick outlines, muted palette (nâu đất #6B4F3A, xanh rêu #4A5D3A,
vàng nghệ #C9A227, đen #14110F), soft grain, no text, no watermark.
```

**Ảnh gốc:** `assets/characters/linh-ref.png` — sinh **một lần**, dùng làm reference cho mọi cảnh.

**6 biểu cảm (đặt tên file thống nhất):**

| File | Biểu cảm | Cảnh dùng | Ghi chú |
|---|---|---|---|
| `linh-01-trung-tinh.png` | trung tính | 2, 5, 7 | mốc so sánh |
| `linh-02-de-y.png` | để ý | 6, 8 | mắt mở hơn, miệng khép |
| `linh-03-so.png` | sợ | 11, 12 | vai nhô, mắt mở |
| `linh-04-nhan-ra.png` | sốc | 13 | **chỉ dùng một lần** |
| `linh-05-dau.png` | đau / tiếc | 14 | mắt nhìn xuống |
| `linh-06-nhe-di.png` | nhẹ đi | 15 | nửa nụ cười, không cười tươi |

---

## 2. Nhân vật phụ — `BÀ TƯ`

| Ô | Nội dung |
|---|---|
| Tên | Bà Tư |
| Vai | người đã mất; xuất hiện trong gương và trong hồi tưởng |
| Tuổi + giới | 60, nữ |
| 3 chi tiết nhìn thấy | tóc bạc búi thấp · mắt phải hơi lé · lưng hơi còng |
| Trang phục | áo bà ba nâu, khăn rằn quàng cổ |
| Bí mật | đã từng gỡ khăn một lần, rất lâu trước đây |
| Giọng | **không nói** trong video này |

**CHARACTER TOKEN:**
```
[TOKEN-BaTu] Bà Tư — nữ 60 tuổi, tóc bạc búi thấp sau gáy, mắt phải hơi lé, lưng hơi còng,
áo bà ba nâu sờn vai trái, khăn rằn quàng cổ, tay chai.
2D flat illustration, thick outlines, muted palette (...), soft grain, no text.
```

**Ảnh gốc:** `assets/characters/batu-ref.png`

---

## 3. Đạo cụ chính (chỉ 1)

| Đạo cụ | Mô tả khoá | Xuất hiện ở cảnh | Ghi chú |
|---|---|---|---|
| Khăn rằn | vải kẻ ô vuông nâu-trắng, tua chỉ ở hai đầu | 3, 4, 8, 10, 13, 15 | **cùng một file tiếng**, cùng một thiết kế |

---

## 4. Bối cảnh (tối đa 2)

| # | Bối cảnh | Ảnh tham chiếu | Nguồn sáng |
|---|---|---|---|
| 1 | Phòng ngủ bà Tư, tối, một bóng đèn vàng | `assets/bg/phong-ngu-ref.png` | đèn ngủ bên trái |
| 2 | Căn phòng **trong gương** — cùng phòng nhưng ban ngày, sạch, không bụi | `assets/bg/phong-guong-ref.png` | nắng từ cửa sổ phải |

> Hai bối cảnh này là **cùng một căn phòng** ở hai trạng thái. Mọi chi tiết kiến trúc phải khớp
> (vị trí cửa, giường, gương) — chỉ đổi ánh sáng và mức bụi. Đây là thứ làm twist "đứng" được.

---

## 5. Checklist trước khi sinh ảnh

- [ ] Mỗi nhân vật có **đúng** 3 chi tiết nhìn thấy, không hơn
- [ ] Token dán **y nguyên** ở mọi prompt (không sửa dấu phẩy)
- [ ] Style suffix giống nhau 100 %
- [ ] Ảnh gốc đã có và đã dùng làm reference
- [ ] Bảng 4 màu có hex
- [ ] Bài kiểm bóng đen: hai nhân vật khác bóng
- [ ] Không nhân vật nào đổi trang phục giữa video
- [ ] Biểu cảm #4 chỉ xuất hiện một lần
