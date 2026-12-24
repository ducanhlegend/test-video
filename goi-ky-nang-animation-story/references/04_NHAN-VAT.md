# NHÂN VẬT — TỪ "TÔI CHỌN AI" ĐẾN "AI VẼ ĐÚNG NGƯỜI ĐÓ"

> Người dùng nói: *"nhân vật tôi chọn"*. Việc của AI không phải hỏi "bạn muốn gì" rồi bịa — mà là **đưa ra 3 lựa
> chọn cụ thể, có lý do**, để người dùng chỉ việc chọn. Sau khi chọn, nhân vật phải **giữ nguyên** đến ảnh cuối.

---

## 1. Bảy ô của một nhân vật (bắt buộc đủ)

| Ô | Ví dụ tốt | Ví dụ xấu |
|---|---|---|
| Tên | "Bà Tư" | "nhân vật nữ" |
| Vai | người kể chuyện / người bị hại / người gây ra | "nhân vật chính" |
| Tuổi + giới | 60, nữ | "trung niên" |
| Ngoại hình (3 chi tiết **nhìn thấy**) | tóc bạc búi thấp, áo bà ba nâu, mắt phải lé nhẹ | "hiền lành, đẹp" |
| Trang phục | áo bà ba nâu + khăn rằn | "đồ bình thường" |
| Bí mật / thiếu hụt | không dám nhìn gương | "có quá khứ buồn" |
| Giọng (nếu có nói) | khàn, chậm, ngắt ở cuối câu | "giọng buồn" |

**Luật:** mọi mô tả phải **nhìn thấy được trên một khung hình**. Nếu không vẽ được, đó không phải mô tả — đó là cảm nhận.

---

## 2. Character token — thứ dán vào MỌI prompt ảnh

```
[TOKEN] Bà Tư — nữ 60 tuổi, tóc bạc búi thấp sau gáy, áo bà ba nâu sờn vai trái,
khăn rằn quàng cổ, mắt phải hơi lé, lưng hơi còng. 2D flat illustration, thick outlines,
muted palette (nâu đất, xanh rêu, vàng nghệ, đen), no text.
```

**Năm luật token:**
1. Đúng **một đoạn**, không xuống dòng, không gạch đầu dòng — để copy dễ.
2. Thứ tự cố định: **tên → tuổi/giới → 3 chi tiết nhìn thấy → trang phục → dáng → style**.
3. Chi tiết **bất biến**: 3 chi tiết đó không được đổi giữa các cảnh (đổi áo = phải có lý do trong truyện).
4. Style suffix **giống y nguyên** ở mọi prompt (cùng chữ, cùng thứ tự, cùng dấu câu).
5. Không nhét cảm xúc/cảnh vào token. Cảm xúc để phần prompt riêng.

**Cấu trúc một prompt ảnh hoàn chỉnh:**
```
[CẢNH] <cỡ cảnh>, <góc nhìn>, <hành động đang xảy ra>
[TOKEN] <dán y nguyên>
[BỐI CẢNH] <1–2 câu tả nơi chốn + nguồn sáng>
[KHÔNG] text, watermark, thêm nhân vật, biến dạng tay, đối xứng hoàn hảo
```

---

## 3. Quy trình giữ nhất quán (5 bước, không nhảy bước)

1. **Sinh 1 ảnh chân dung trung cảnh** cho mỗi nhân vật → chọn 1 ảnh làm **ảnh gốc**.
2. Lưu ảnh gốc vào `assets/characters/<ten>-ref.png`.
3. Mọi ảnh sau: dùng **ảnh gốc làm reference** (image-to-image / "character reference" / "style reference" tuỳ công cụ)
   + dán token.
4. Sinh **bảng biểu cảm 6 khung** (xem §4) — cũng từ ảnh gốc.
5. Nếu một ảnh lệch → **sửa hoặc bỏ**, không dùng. Một khung lệch làm hỏng cả video.

> Nếu công cụ ảnh của bạn **không** có reference: chấp nhận rủi ro, nhưng giảm số cảnh có mặt nhân vật,
> và ưu tiên cảnh từ phía sau / bóng / cận chi tiết.

---

## 4. Bảng biểu cảm 6 khung (đủ cho 60 giây)

| # | Biểu cảm | Dùng ở nhịp | Ghi chú vẽ |
|---|---|---|---|
| 1 | trung tính | 1–2 | mốc so sánh, phải "sạch" |
| 2 | để ý / hơi căng | 4–5 | mắt mở hơn, miệng khép |
| 3 | sợ | 6–7 | mắt mở, đồng tử nhỏ, vai nhô |
| 4 | sốc / nhận ra | 8 | mắt mở tối đa, **giữ 1.5 s** |
| 5 | đau / tiếc | 8–9 | mắt nhìn xuống, môi dưới run |
| 6 | nhẹ đi / an | 9 | chỉ một nửa nụ cười — đừng cười tươi |

**Luật:** biểu cảm #4 **chỉ xuất hiện một lần** trong cả video. Dùng hai lần = twist mất giá.

---

## 5. Bài kiểm bóng đen (silhouette test)

Tô đen nhân vật. Nếu vẫn nhận ra ai (nhờ dáng, tóc, mũ, gậy, khăn) → thiết kế đạt.
Nếu hai nhân vật có bóng giống nhau → đổi một chi tiết dáng (cao/thấp, gầy/đậm, có/không mũ).

**Bắt buộc với hoạt hình:** người xem nhìn 1.5 giây mỗi cảnh; dáng phải đọc được ngay.

---

## 6. Ba bộ nhân vật mẫu (để bạn chọn, không phải để chép)

**Bộ A — "Người kể là người trong cuộc"** (hợp ngôi 1)
- Nhân vật 1: người kể, 25–35, mặc đồ lao động, có một vết sẹo nhỏ ở tay.
- Nhân vật 2: người lớn tuổi, ngồi một chỗ, luôn có một vật trên tay.
- Bối cảnh: 1 căn nhà + 1 con đường.

**Bộ B — "Người kể là người chứng kiến"** (hợp A→C)
- Nhân vật 1: đứa trẻ 10–12 tuổi, tóc ngắn, ba lô quá khổ.
- Nhân vật 2: người hàng xóm, mặt luôn khuất một nửa.
- Bối cảnh: 1 sân chung cư + 1 hành lang.

**Bộ C — "Người kể là chính nạn nhân đã chết"** (hợp C→A, twist mạnh)
- Nhân vật 1: người kể, xuất hiện **không có bóng** (gieo từ cảnh 2).
- Nhân vật 2: người đang tìm, mặc áo mưa.
- Bối cảnh: 1 trạm xe buýt + 1 căn phòng.

> Cả ba bộ đều tuân ngân sách: ≤ 2 bối cảnh, ≤ 3 nhân vật, 1 đạo cụ chính.

---

## 7. Những thứ phá nhất quán (tránh tuyệt đối)

| Lỗi | Vì sao chết | Sửa |
|---|---|---|
| Đổi trang phục giữa video không có lý do | người xem tưởng nhân vật khác | một bộ đồ cho cả video |
| Mỗi ảnh một style | trông như ghép từ 5 phim | style suffix cố định |
| Thêm nhân vật phụ "cho vui" | loãng, vượt ngân sách 3 | cắt |
| Đổi màu tóc/chi tiết nhỏ | mắt người nhận ra ngay | khoá 3 chi tiết bất biến |
| Nhân vật nói quá nhiều | hoạt hình 60 s không đủ thời gian khẩu hình | dùng người kể thay thoại |
| Vẽ tay 5 ngón ở cảnh cận | lỗi AI kinh điển | tránh cảnh cận bàn tay, hoặc che bằng đạo cụ |
