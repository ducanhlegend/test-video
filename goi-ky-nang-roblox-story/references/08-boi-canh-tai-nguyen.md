# BỐI CẢNH, NHÂN VẬT & TÀI NGUYÊN

---

## 1. Số lượng và nhịp địa điểm

| Luật | Vì sao |
|---|---|
| **≥ 6 địa điểm** cho phim 2 phút | Một con phố + một căn bếp làm phim phẳng đi rất nhanh |
| Mỗi địa điểm mở bằng **cảnh rộng hoặc cảnh cao** | Người xem phải biết mình đang ở đâu trước khi quan tâm ai ở đó |
| Một địa điểm chỉ được "trở lại" **một lần**, và lần thứ hai phải khác (ánh sáng, mùa, hư hại) | Trở lại y nguyên = lặp hình |
| Địa điểm cuối phải **khác rõ** địa điểm đầu (ánh sáng + thời tiết) | Đánh dấu cung cảm xúc đã đi qua |

Ví dụ cấu trúc 6 địa điểm cho một phim 2 phút:
1. Cảnh rộng giới thiệu thế giới (ngoài trời, sáng)
2. Nơi người kể bị chế giễu (sân trường / con phố)
3. Nhà — phòng riêng (ấm, nhỏ)
4. Nơi xảy ra biến cố (cảnh đêm, rộng)
5. Nơi hành động cao trào (hẹp, tối, nhiều vật cản)
6. Đoạn kết (cùng cảnh 1 nhưng khác ánh sáng/khác chi tiết)

---

## 2. Vật liệu theo vùng — không gán tay từng phần

Bài học: "nhà vàng thì không có gạch" [KỂ]. Nguyên nhân không phải thiếu vật liệu, mà là **gán thủ công nên sót**.

Định nghĩa **quy tắc vùng** một lần, dùng cho mọi cảnh:

| Vùng | Vật liệu | Ghi chú |
|---|---|---|
| Đường / lối đi | cát, sỏi, đá lát | thô, sáng hơn nền |
| Sân / đất trống | đất, cỏ khô | tối hơn đường |
| Tường nhà | gạch, gỗ, tôn | **mỗi căn một biến thể** để không giống nhau |
| Mái | tôn, ngói | phản sáng nhẹ để tách khỏi trời |
| Nước | mặt nước phẳng + gợn | phải có phản chiếu mờ |
| Nội thất | gỗ bóng thấp, vải | không bóng như nhựa |

**Quy tắc vàng:** nếu một bề mặt xuất hiện trong ≥ 3 cảnh, nó phải được định nghĩa ở **một chỗ** và mọi cảnh
dùng lại. Sửa một lần, đúng mọi nơi.

---

## 3. Nhân vật — bảng bắt buộc

Lập bảng này **trước** khi dựng, và giữ nó là nguồn sự thật duy nhất:

| Tên | Vai | Chiều cao (đơn vị) | Màu chủ đạo | Trang phục | Loại đầu | Nét mặt có | Xuất hiện ở cảnh |
|---|---|---|---|---|---|---|---|
|  |  |  |  |  |  |  |  |

Luật:
- **Một màu chủ đạo mỗi nhân vật**, và màu đó phải sống được dưới **ánh đêm** (vàng sẽ thành cam; đỏ sẽ thành nâu).
  Kiểm bằng cách render một khung dưới ánh đêm trước khi duyệt.
- **Không ai mặc bộ đồ giống nhân vật chính của kênh mẫu** (đây là ranh giới bản quyền nhận diện).
- Tỷ lệ và loại đầu **nhất quán toàn bộ**: bố không được nhỏ hơn con (#7 trong sổ lỗi).
- Màu quần áo **phẳng**, chi tiết in; không gradient, không vải thật.

---

## 4. Đám đông

- **2–3 lớp chiều sâu**, không đứng một hàng ngang.
- Mỗi người trong đám đông vẫn có **mặt và hướng nhìn**; "đám đông không mặt" đọc ra là đồ trang trí.
- Đám đông **có chuyển động** ở cảnh phố (đi lại), đứng yên chỉ ở cảnh đối thoại.
- Giữ đám đông **ra khỏi làn đi** của nhân vật chính, nếu không sẽ xuyên nhau.

---

## 5. Vật trang trí (prop)

- Mọi cảnh > 1,5 s: **≥ 2 prop**.
- Prop phải **thuộc về thế giới đó** (thùng, xe đạp, chậu cây, biển hiệu), không phải vật ngẫu nhiên.
- Prop **có chức năng kể chuyện** đắt hơn prop trang trí: một tấm biển giá, một cái xô, một sợi dây.
- Cùng một prop xuất hiện ở hai cảnh phải **giống hệt** (kích thước, màu) — dùng thư viện, không dựng lại.

---

## 6. Máy tạo mô hình bằng AI (nếu dùng)

Đây là công cụ hấp dẫn và cũng là cái bẫy. Bài học thực tế [KỂ]:

- Gõ một câu đơn giản ("Chùa Một Cột") → ra **một cái tháp kiểu Trung Quốc, hai mái, có chóp vàng**. Sai hoàn toàn.
- Viết mô tả kỹ (một cột, một mái, ao vuông) → ra **gần giống**.
- Bản "đẹp nhất" lại **tự mọc thêm bốn cái chân**.
- **Mỗi lần tạo là một món được lưu vĩnh viễn vào tài khoản.** Thử 10 lần = 10 món trong kho. Đây là chi phí ẩn
  cả về dung lượng lẫn về quản lý tài nguyên.

**Quy trình đề xuất:**
1. Viết **bản mô tả kỹ** trước (số cột, số mái, hình ao, tỷ lệ, vật liệu, màu) — không bao giờ gõ một câu.
2. Tạo **2 bản mẫu** cho một kiểu nhà/vật.
3. Kiểm bằng 1 khung: hướng, tỷ lệ, chi tiết thừa (chân thừa, mái thừa).
4. Nếu đạt: **nhân bản** từ mẫu (2 căn mẫu → 24 căn) thay vì tạo mới.
5. Vật nào cần **bật/tắt đúng lúc trong truyện** (đèn đường, cửa) thì **tự dựng từ khối**, không dùng mô hình tạo sẵn —
   vì mô hình tạo sẵn không có cấu trúc điều khiển được.

---

## 7. Vệ sinh tài nguyên (bắt buộc, 5 mục)

1. **Gỡ mọi script** đi kèm mô hình tải về (duyệt toàn bộ phần tử con, xoá loại script).
2. **Khoá vị trí** mọi phần tĩnh.
3. **Chuẩn hoá hướng**: mặt trước nhìn về −Z; kiểm bằng một khung.
4. **Ghi kích thước thật** vào sổ tài nguyên (rộng × cao × sâu) — dùng để tính khoảng cách máy quay.
5. **Đặt vào thư viện có tên** (`Bối cảnh/…`, `Prop/…`, `Nhân vật/…`) để lần sau **dùng lại**, không tải lại.

---

## 8. Bản quyền & an toàn nội dung

- Chỉ dùng tài nguyên có quyền sử dụng (tự dựng, mua, hoặc giấy phép cho phép). Ghi nguồn vào báo cáo.
- Không logo, nhãn hiệu, nhân vật có bản quyền của bên thứ ba.
- Nội dung: kinh dị **nhẹ đến vừa**, không máu me, không bạo lực đồ hoạ; nhắm khán giả phổ thông.
  Căng thẳng đến từ **lựa chọn, bí ẩn, không gian, âm thanh**, không từ hình ảnh gây sốc.
- Không dùng câu chuyện/nhân vật của kênh khác làm sản phẩm; bài tập chép lại để học thì **không đăng**.

---

## 9. Ngân sách dung lượng (vì máy người dùng có thể chật)

| Thứ | Nên giữ | Nên xoá |
|---|---|---|
| Khung hình trung gian | chỉ khung của cảnh đang sửa | toàn bộ khung sau khi đã ghép và duyệt |
| Bản render | bản cuối + 1 bản nháp gần nhất | mọi bản nháp cũ |
| Bảng khung (contact sheet) | giữ — rất nhẹ, dùng để so sánh | — |
| Mô hình tạo bằng AI | giữ 2 mẫu/kiểu | các bản thử sai (dọn ngay, vì chúng vĩnh viễn) |
| WAV | bản đã duyệt + bản gốc | bản thử |

Trước khi bắt đầu một phim mới: kiểm dung lượng trống, và **nói cho người dùng biết** nếu cần dọn.
