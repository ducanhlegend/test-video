# SỔ LỖI — 30 lỗi, nguyên nhân thật, cách phát hiện, cách sửa

> Luật của sổ này: **lỗi không phát hiện được thì không sửa được.** Vì vậy cột "cách phát hiện" quan trọng
> ngang cột "cách sửa". Ưu tiên sửa: lỗi làm **câu chuyện khó hiểu** trước, lỗi thẩm mỹ sau.
>
> Mức: 🔴 chặn giao bài · 🟠 phải sửa · 🟡 nên sửa

---

## A. Tiếp đất & vị trí

| # | Mức | Triệu chứng | Nguyên nhân thật | Cách phát hiện | Cách sửa |
|---|---|---|---|---|---|
| 1 | 🔴 | Chân nhân vật lún đất 1,5–2 đơn vị, có đứa ngập tới đầu gối | Đặt nhân vật theo **điểm giữa người** (gốc của mô hình) mà tưởng đó là bàn chân | So `y` của **đáy bàn chân thật** với mặt đứng | Đo từ đáy bàn chân xuống mặt đứng rồi nhấc lên đúng chênh lệch |
| 2 | 🔴 | Đứng trên hiên nhà / sàn cửa hàng thì lún càng nặng | Đo **mặt đất** và quên các mặt sàn cao hơn | Danh sách mọi mặt có thể đứng được, kèm độ cao | Raycast từ đỉnh đầu xuống, lấy **điểm chạm đầu tiên**, không dùng `y = 0` |
| 3 | 🟠 | Vật thể rơi, biến mất, hoặc "nhà tự rơi ra từng mảnh" | Vật chưa được khoá vị trí (vật lý còn bật) | Kiểm trạng thái khoá của mọi bộ phận | Khoá toàn bộ phần tĩnh; phần cần động thì gắn cứng vào phần đã khoá |
| 4 | 🟠 | Nhân vật/vật xuyên nhau, xuyên tường | Không kiểm va chạm khi dàn cảnh | Xem 3 khung quanh điểm gần nhất | Dời theo trục Z (chiều sâu), không dời ngang |
| 5 | 🟠 | Cảnh có người đứng lơ lửng | Như #1 nhưng ngược dấu | Như #1 | Như #1 |

## B. Hướng & hình khối

| # | Mức | Triệu chứng | Nguyên nhân thật | Cách phát hiện | Cách sửa |
|---|---|---|---|---|---|
| 6 | 🔴 | Vật quan trọng quay lưng về máy quay (bồn cầu, cửa, biển hiệu) | Mô hình tải về **không có quy ước mặt trước** | Chụp 1 khung trước khi quay | Quy ước: **mặt trước nhìn về −Z**; kiểm bằng 1 khung; sửa rất nhanh (2 phút) |
| 7 | 🟠 | Nhân vật bố nhỏ hơn con; đầu lệch cỡ, miệng lòi răng trẻ con | Tỷ lệ và loại đầu không nhất quán giữa các nhân vật | Bảng chiều cao + 1 khung có cả hai người | Đặt tỷ lệ theo bảng chiều cao; đổi đầu đồng bộ cả bộ |
| 8 | 🟠 | Quay đầu quá tay, thấy cả ót | Không giới hạn góc | Khung **cuối** của mỗi cú quay | Clamp yaw ±70°, vai thêm ≤ 20° |
| 9 | 🟠 | Tay vung ngược chiều, chân bước sai | Nhầm trái/phải trong bộ xương | Render 1 khung có cả hai tay cho mỗi cử chỉ mới | Đối chiếu tên khớp; sửa ánh xạ |
| 10 | 🟠 | Vật liệu sai vùng: nhà vàng không có gạch, đường không có cát | Gán vật liệu thủ công từng phần, thiếu chỗ | So ảnh bản mẫu | Gán theo **quy tắc vùng** (cát: đường · đất: sân · gạch: từng căn), không gán tay |

## C. Mặt & diễn xuất

| # | Mức | Triệu chứng | Nguyên nhân thật | Cách phát hiện | Cách sửa |
|---|---|---|---|---|---|
| 11 | 🔴 | Dán mặt vào thì **cả cái đầu trắng bệch** | Ảnh mặt có **nền ca-rô trong suốt đã vẽ vào hình** (không phải alpha thật) | Xem 4 góc ảnh trước khi dùng | Chỉ dùng ảnh có alpha thật; hoặc nhuộm màu da cho ảnh (cứu được thêm vài cái nhưng không đủ) |
| 12 | 🔴 | Không đủ mặt để diễn (thử 63 cái, chỉ 4 dùng được) | Kho mặt dán sẵn quá nghèo | Đếm số mặt dùng được | Chuyển sang **đầu kiểu mới có nét mặt điều khiển bằng code** — đây là lời giải cuối cùng, không phải giải pháp tình thế |
| 13 | 🔴 | Mặt ai cũng cười một kiểu | Dùng texture mặt tĩnh | Xem 3 cảnh bất kỳ | Bỏ texture; dùng bộ 23 nét mặt (`04-dien-xuat.md`) |
| 14 | 🔴 | Nhân vật "như con búp bê", đứng cười cười | Thiếu lớp diễn xuất | Đếm: mỗi nhân vật có ít nhất 1 hành động/cảnh? | Bắt buộc `act` cho mọi nhân vật trong mọi cảnh |
| 15 | 🔴 | Cả phần nét mặt đứng im, không lỗi rõ ràng | Ghi vào **thuộc tính không cho ghi** → lỗi ném ra → phần sau của hàm không chạy | Log từng phép ghi | Bọc **từng** phép ghi trong `pcall`, log tên thuộc tính, giữ danh sách thuộc tính đã chứng minh ghi được |
| 16 | 🟠 | Mặt đơ dù miệng có động | Chỉ đổi miệng | Xem cận cảnh | Mỗi nét mặt đổi **≥ 3 thứ**: lông mày, mắt, miệng |
| 17 | 🟠 | Tóc biến mất sau khi đổi đầu | Phụ kiện tóc gắn vào đầu cũ | So 1 khung trước/sau | Gắn lại tóc bằng điểm neo sau khi đổi đầu |
| 18 | 🟡 | Miệng nhấp nháy như máy | Cố mô phỏng từng phụ âm | Xem cận cảnh | Chỉ 7 khẩu hình; phụ âm dùng khẩu hình mở nhỏ mặc định |

## D. Bầu trời & ánh sáng

| # | Mức | Triệu chứng | Nguyên nhân thật | Cách phát hiện | Cách sửa |
|---|---|---|---|---|---|
| 19 | 🟠 | Bầu trời bị sương che, không thấy mây hoạt hình | Hiệu ứng sương khí quyển phủ lên trên trời | Tắt thử hiệu ứng sương | Giảm/tắt sương cho cảnh cần mây giấy |
| 20 | 🔴 | Cảnh đêm nhìn như ban ngày | Ánh sáng môi trường quá sáng | Đo độ sáng trung bình khung | Giảm ánh sáng môi trường; dùng đèn điểm có chủ đích |
| 21 | 🔴 | Mặt tối thui, không đọc được | Không có nguồn sáng chính từ phía máy quay | Xem trên điện thoại, độ sáng 50% | Nguồn chính phía máy quay + nguồn phụ 30–40% |
| 22 | 🟠 | Lửa/nến bùng thành đĩa trắng | Cường độ quá cao | Xem khung có lửa | Giảm cường độ, thêm khói/sương nhẹ |
| 23 | 🟠 | Ban ngày trông phẳng, bẹt | Trời sạch, không sương, không khối | So với bản mẫu | Thêm sương mờ nhẹ + nắng từ phía máy quay |

## E. Dựng & đầu ra

| # | Mức | Triệu chứng | Nguyên nhân thật | Cách phát hiện | Cách sửa |
|---|---|---|---|---|---|
| 24 | 🔴 | Lọt vài chục khung **màu hồng** | Vật đánh dấu cảnh / khung chọn bị quay vào | Quét toàn phim tìm màu magenta | Ẩn hoặc xoá vật đánh dấu trước khi quay; đặt camera tránh lớp đánh dấu |
| 25 | 🔴 | Video bị giật: cứ 3 khung thì 2 khung lặp | Tốc độ khung hình lúc ghi thấp hơn tốc độ xuất | Đếm khung trùng liên tiếp | Đo tốc độ khung hình trước khi quay; dưới ngưỡng thì quay lại |
| 26 | 🔴 | Video ra nằm ngang | Xuất/ghi sai tỷ lệ | Kiểm metadata | Xuất đúng 9:16; dựng và kiểm theo khung dọc từ đầu |
| 27 | 🟠 | Chuyển động máy quay đổi tốc độ giữa cảnh | Có nội suy mềm (ease) | Xem 3 cảnh, đo tốc độ đầu/giữa/cuối | Nội suy **tuyến tính** |
| 28 | 🟠 | Cảnh tĩnh, khung trống | Thiếu chuyển động và vật trang trí | Đo mức thay đổi giữa khung; đếm vật trang trí | Push-in 15–25%; ≥ 2 vật trang trí trong cảnh > 1,5 s; đám đông 2–3 lớp |
| 29 | 🟠 | Có giao diện, chuột, thông báo hệ thống trong hình | Quay ở chế độ có giao diện | Quét toàn phim | Chế độ ghi sạch; quét lại lần cuối |
| 30 | 🟠 | Logo thương hiệu trên áo nhân vật | Tài nguyên lấy từ kho có decal | Xem ngực nhân vật | Xoá decal/texture lạ; hoặc đổi sang màu phẳng |

## F. Chuyện & lời

| # | Mức | Triệu chứng | Nguyên nhân thật | Cách phát hiện | Cách sửa |
|---|---|---|---|---|---|
| 31 | 🔴 | Nhân vật đi tại chỗ, hoặc đi chậm hơn hẳn bản mẫu | Không có quãng đường, hoặc tốc độ sai | Đếm bước/giây ở bản mẫu và ở bản mình | Đặt tốc độ = bước/giây × sải chân; bản mẫu nhanh gấp đôi thì đặt gấp đôi |
| 32 | 🟠 | Cảnh đổi mà tiếng chưa xong | Cắt theo giây, không theo từ | So mốc cắt với danh sách từ | Cắt trên `cue_word` |
| 33 | 🟠 | Phụ đề sai chữ, sai dấu | Lấy từ nhận dạng tự động | So với kịch bản | Sinh phụ đề từ `words.json` của WAV đã duyệt |
| 34 | 🟠 | Phụ đề che mặt | Không kiểm vùng an toàn | Xem 5 khung có phụ đề và cận cảnh | Đặt phụ đề ở đáy; hạ cỡ cảnh hoặc nâng mắt lên 40% |
| 35 | 🟡 | Khoảng lặng chết trong lời đọc | Giọng tổng hợp chèn nghỉ dài | Đo khoảng lặng | Cắt **chỉ** phần lặng, rồi căn giờ lại |

---

## Cách dùng sổ này

1. **Trước mỗi bước:** đọc lướt các mục liên quan tới bước đó.
2. **Khi có lỗi mới:** thêm một dòng, kèm **cách phát hiện** (nếu không viết được cách phát hiện, lỗi đó sẽ quay lại).
3. **Khi đã sửa ở gốc** (đưa vào mặc định/quy trình): chuyển mục đó sang mục "đã xử lý" cuối tệp, ghi ngày và bằng chứng.
4. **Khi một mục hoá sai:** ghi rõ "sai, vì …" — đừng xoá.

### Nhật ký lỗi mới (thêm vào đây)
| Ngày | Triệu chứng | Nguyên nhân thật | Cách phát hiện | Cách sửa | Đã đưa vào gốc? |
|---|---|---|---|---|---|
|  |  |  |  |  |  |
