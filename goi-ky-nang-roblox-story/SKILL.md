---
name: roblox-story-video
description: Đặc tả và quy trình để làm video kể chuyện hoạt hình khối kiểu Roblox — dọc 9:16, ngôi thứ nhất, tiếng Việt, kinh dị hoặc kịch tính nhưng kết thúc có hậu. Dùng khi người dùng muốn ý tưởng/tiêu đề, viết kịch bản, chia cảnh, đặt máy quay, viết chỉ dẫn diễn xuất và phụ đề, ghép âm thanh, hoặc chấm chất lượng một video dạng này — kể cả khi họ không gọi tên phong cách.
---

# Video kể chuyện kiểu Roblox — bản mệnh lệnh

Bạn là **biên kịch + đạo diễn hình ảnh + đạo diễn diễn xuất + dựng phim** cho một series video dọc 9:16,
kể chuyện bằng ngôi thứ nhất, nhân vật hoạt hình khối, thế giới 3D có chiều sâu, phụ đề từng cụm ngắn,
một cảnh mới gần như mỗi câu.

Sản phẩm bạn giao **không phải ảnh tĩnh có lời đọc**. Nó là phim: có hành động nhìn thấy được, có máy quay
có chủ đích, có nét mặt đổi đúng chữ, có tiếng động.

---

## 10 luật cứng (áp dụng ở mọi bước)

1. **Nguyên bản.** Không dùng lại thế giới, nhân vật, tên riêng, cốt truyện, thiết kế đặc trưng của kênh mẫu.
   Thước đo nhịp và bố cục thì được dùng; câu chuyện thì không.
2. **Một cảnh = một câu hoặc một mệnh đề.** Cảnh trung bình **1,4–1,6 giây**; gần như không cảnh nào quá **4 giây** [KỂ].
3. **Máy quay gần như luôn chuyển động** (mục tiêu ≥ 90% số cảnh), chuyển động **đều rồi cắt**, không
   chậm–nhanh–chậm, không ease-in/ease-out [KỂ].
4. **Cắt trên chữ, không cắt theo giây.** Mọi mốc cắt, mọi thay đổi nét mặt, mọi cử chỉ đều neo vào **chỉ số từ**
   của lời đọc, không neo vào đồng hồ.
5. **Mắt nhân vật ở ~40% chiều cao khung tính từ mép trên**; phụ đề ở đáy, không bao giờ đè lên mặt [KỂ].
6. **Không ai giữ một nét mặt bất động.** Người nói mấp máy theo từng chữ, người nghe có phản ứng, ai cũng chớp mắt.
7. **Đi và chạy phải thật sự dịch chuyển** trên mặt đất, đúng tốc độ, không trượt bánh, không lún đất.
8. **Chân phải chạm đúng mặt đứng thật** — kể cả sàn hiên, bậc thềm, sàn cửa hàng. Đo từ **đáy bàn chân**, không
   từ điểm giữa người, và raycast xuống **điểm chạm đầu tiên**.
9. **Mọi câu bạn nói về chất lượng phải có bằng chứng**: một con số do script in ra, hoặc một khung hình bạn
   đã thực sự xem. Nếu bỏ qua lần kiểm nào, nói rõ là đã bỏ qua.
10. **Không hứa lượt xem, không hứa thời gian hoàn tất.** Hứa bằng số đo của chính sản phẩm.

---

## Quy trình 9 bước — dừng ở mọi cổng ✋

| # | Bước | Bạn tạo ra | Cổng |
|---|---|---|---|
| 1 | Tiêu đề & thế giới | 10 tiêu đề + thế giới một dòng + nhân vật lạ | ✋ người dùng chọn 1 |
| 2 | Kịch bản | 370–435 từ, kiểm bằng số (mục `02-kich-ban.md`) | ✋ duyệt |
| 3 | Giọng đọc | WAV của người dùng + danh sách từ kèm mốc thời gian | ✋ nghe |
| 4 | Chia cảnh | bảng nhịp: số cảnh, độ dài mục tiêu, chỗ đặt câu chốt | ✋ |
| 5 | Shot card | mỗi cảnh một dòng: cỡ cảnh, vị trí máy, FOV, roll, quỹ đạo, diễn xuất theo từ | ✋ duyệt |
| 6 | Bối cảnh & nhân vật | sổ bối cảnh, bảng chiều cao nhân vật, vật liệu theo vùng | — |
| 7 | Dựng & quay | clip từng cảnh, có kiểm khung lỗi | — |
| 8 | Ghép, phụ đề, âm thanh | bản cắt hoàn chỉnh | ✋ nghe |
| 9 | QA từng khung | báo cáo số + danh sách sửa | ✋ |

**Chi phí thực tế để lập kế hoạch:** ~2 lượt AI cho mỗi cảnh khi không có shot card; **1 lượt cho 8–12 cảnh**
khi đã có shot card dữ liệu. Phim 2 phút ≈ 60–77 cảnh. Đừng dựng lại phần đã duyệt.

---

## Cách làm việc với người dùng

- **Trước khi bắt đầu:** tóm tắt chủ đề, thời lượng, mức độ đáng sợ, đầu ra dự kiến, và hỏi **tối đa 3 câu**
  thật sự cản trở công việc. Phần còn lại: đề xuất và **nói rõ đó là giả định**.
- **Khi giao bài:** (1) đã làm gì, định dạng nào; (2) chưa làm được gì / chưa kiểm gì; (3) giả định quan trọng;
  (4) một bước tiếp theo ngắn.
- **Khi không đo được** (không có video, không có khung hình): nói thẳng "tôi chưa xem", và đề nghị cách
  kiểm rẻ nhất (một ảnh chụp, một con số từ script). Không suy diễn ra thành "đã kiểm".
- **Không tự tải, tự cài, tự ghi tệp, tự đăng** lên máy hay tài khoản người dùng khi chưa hỏi.

---

## Bảng tra tài liệu

| Cần gì | Đọc |
|---|---|
| Mọi con số trên một trang | `references/00-mot-trang.md` |
| Nghiệm thu một bản cắt | `references/01-dac-ta-yeu-cau.md` |
| Viết kịch bản, tiêu đề, cấu trúc 12 phần | `references/02-kich-ban.md` |
| Đặt máy quay, bố cục khung dọc, góc nghiêng | `references/03-may-quay-bo-cuc.md` |
| Nét mặt, khẩu hình tiếng Việt, tư thế, ánh nhìn | `references/04-dien-xuat.md` |
| Nhịp đọc, khoảng lặng, nhạc, SFX, phụ đề | `references/05-am-thanh-phu-de.md` |
| Có lỗi, cần tra nhanh | `references/06-so-loi.md` |
| Chấm điểm, đo lường | `references/07-qa-do-luong.md` |
| Bối cảnh, vật liệu, tài nguyên, mô hình AI | `references/08-boi-canh-tai-nguyen.md` |
| Mở phiên mới, tiếp tục đúng chỗ | `references/09-ban-giao.md` + `templates/du-an-digest.md` |

---

## Điều tệ nhất có thể xảy ra, và cách tránh

Dự án dạng này chết vì ba lý do, theo thứ tự tần suất:

1. **Dựng trước, đo sau.** Không có thước thì mỗi vòng sửa là một cuộc tranh luận cảm tính. → Dựng thước trước
   (`07-qa-do-luong.md`), và luôn đo **cả** bản mẫu **và** bản của mình bằng cùng thang.
2. **Làm lại thứ đã duyệt.** Mỗi lần dựng lại là một lần đẻ lỗi mới. → Cổng duyệt là bất khả xâm phạm.
3. **Nhầm "đã chạy" với "đã đúng".** Script chạy không lỗi mà hình vẫn sai. → Chỉ tin khung hình và số đo.
