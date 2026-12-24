# IMAGE PROMPT BLOCK — mẫu dựng prompt cho từng cảnh

> Mỗi cảnh = **4 khối**, đúng thứ tự, không thêm bớt. Copy cả khối vào công cụ ảnh.
> Token và style suffix **không được sửa** giữa các cảnh — đây là chỗ 90 % người mới làm sai.

---

## Cấu trúc

```
[CẢNH]     cỡ cảnh, góc nhìn, hành động đang xảy ra (1 câu)
[TOKEN]    character token — dán y nguyên từ character-bible.md
[BỐI CẢNH] nơi chốn + nguồn sáng + thời điểm (1-2 câu)
[KHÔNG]    danh sách loại trừ (giống nhau ở mọi cảnh)
```

---

## Ví dụ 1 — cảnh 1 (WS, góc trước, push)

```
[CẢNH] Wide shot, camera ngang tầm mắt, một căn phòng ngủ tối, mọi tấm gương treo trên tường
đều bị phủ một tấm khăn vải trắng, một tấm khăn lớn hơn phủ tấm gương lớn nhất.
[TOKEN] (cảnh này không có người — bỏ khối này)
[BỐI CẢNH] Phòng ngủ cũ, giường gỗ, cửa sổ đóng, một bóng đèn ngủ vàng bên trái, bụi lơ lửng
trong ánh sáng. Đêm.
[KHÔNG] người, chữ, watermark, ánh sáng phẳng, bố cục đối xứng hoàn hảo.
2D flat illustration, thick outlines, muted palette (nâu đất #6B4F3A, xanh rêu #4A5D3A,
vàng nghệ #C9A227, đen #14110F), soft grain, no text, no watermark. 9:16, 1080x1920.
```

---

## Ví dụ 2 — cảnh 10 (ECU bàn tay, static) — chỗ dễ lỗi nhất

```
[CẢNH] Extreme close-up, góc từ trên xuống, một bàn tay nữ đang nắm góc tấm khăn vải kẻ ô
vuông nâu-trắng, các ngón tay hơi run.
[TOKEN] Linh — nữ 22 tuổi, tóc đen ngắn ngang tai, áo thun trắng rộng, quần ngủ xám,
chân đất, nốt ruồi nhỏ dưới đuôi mắt trái, vai gầy, dáng đứng hơi thu người.
[BỐI CẢNH] Bàn tay đặt trên khung gương gỗ cũ, ánh đèn ngủ vàng từ trái, nền tối mờ.
[KHÔNG] chữ, watermark, bàn tay 6 ngón, móng sơn, nhẫn, đồng hồ.
2D flat illustration, thick outlines, muted palette (...), soft grain, no text. 9:16, 1080x1920.
```

> **Cảnh bàn tay:** đếm ngón trước khi dùng. Nếu công cụ hay vẽ 6 ngón → đổi sang cảnh từ cổ tay trở xuống
> hoặc để khăn che phần lớn bàn tay.

---

## Ví dụ 3 — cảnh 14 (ECU, static, khung twist)

```
[CẢNH] Extreme close-up on a mirror reflection: a young woman's face inside the mirror is smiling,
around her neck is a checkered brown-white scarf, while in the foreground (outside mirror) the same
woman's hands hang empty and her mouth is closed. Same face, opposite expressions.
[TOKEN] Linh — nữ 22 tuổi, tóc đen ngắn ngang tai, áo thun trắng rộng, nốt ruồi nhỏ dưới đuôi
mắt trái. Bà Tư — khăn rằn kẻ ô vuông nâu-trắng, tua chỉ hai đầu.
[BỐI CẢNH] Khung gương gỗ, ánh sáng lạnh từ trong gương, ánh sáng vàng ấm ngoài đời, viền gương
hơi mờ. Đêm.
[KHÔNG] chữ, watermark, hai khuôn mặt khác nhau, tay nắm tay, hiệu ứng ma mờ.
2D flat illustration, thick outlines, muted palette (...), soft grain, no text. 9:16, 1080x1920.
```

**Vì sao ví dụ 3 viết bằng tiếng Anh:** các công cụ ảnh hiểu "same face, opposite expressions" tốt hơn
tiếng Việt. Token vẫn giữ tiếng Việt — đó là định danh, không phải mô tả.

---

## Bảng kiểm prompt (mỗi cảnh)

- [ ] Đủ 4 khối, đúng thứ tự
- [ ] `[CẢNH]` nói **hành động đang xảy ra**, không nói cảm xúc trừu tượng
- [ ] Token dán y nguyên (không sửa một dấu phẩy)
- [ ] Bối cảnh có **nguồn sáng** và **thời điểm**
- [ ] `[KHÔNG]` có "text, watermark"
- [ ] Style suffix giống hệt cảnh trước
- [ ] Chừa vùng trống 62–78 % cho phụ đề
- [ ] Không có chữ trong ảnh

---

## Mẹo dùng với từng loại công cụ

| Công cụ | Cách dùng token |
|---|---|
| Có "character reference" / "image reference" | dùng ảnh gốc + token ngắn (3 chi tiết) |
| Chỉ text-to-image | dán **đầy đủ** token mỗi lần; chấp nhận lệch nhẹ |
| Có "style reference" | dùng một ảnh chuẩn style cho tất cả cảnh |
| Có "seed" | ghi lại seed của ảnh gốc vào `character-bible.md` |

**Khi ảnh ra sai liên tục 3 lần:** đổi cảnh đó sang `MS` từ phía sau, hoặc dùng bóng/đồ vật thay mặt người.
Đừng đốt 30 lần sinh ảnh cho một cảnh.
