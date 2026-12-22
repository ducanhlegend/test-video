# CHANGELOG — Gói kỹ năng video kể chuyện kiểu Roblox

## 1.0 — 2026-12-22

**Bản đầu tiên.** Đóng gói từ: transcript một video phân tích của một YouTuber (kênh "Mình là Minh"), hồ sơ
bàn giao dự án Roblox trong Drive, tài liệu hướng dẫn sản xuất 175 dòng, bộ skill code-rendered đã có
(`blocky-3d-story-video`, gồm SKILL.md, `lab/lessons.md`, `qa-and-learning.md`, `story-format.md`,
`title-script-style.md`), và các phép đo thực hiện trong phiên làm việc (WAV 125,01 s: 41 khoảng lặng > 0,15 s,
trung vị 0,15 s, dài nhất 0,5 s, tổng lặng 6,9 s).

### Nội dung
- `SKILL.md` — mệnh lệnh cho AI: vai trò, 10 luật cứng, quy trình 9 bước có cổng duyệt, chi phí thực tế.
- `references/00-mot-trang.md` — mọi con số trên một trang.
- `references/01-dac-ta-yeu-cau.md` — đặc tả nghiệm thu MUST/SHOULD (A1–H5), kèm cách kiểm từng mục.
- `references/02-kich-ban.md` — luật kịch bản, cấu trúc 12 phần, tiêu đề, hiệu chỉnh cho tiếng Việt.
- `references/03-may-quay-bo-cuc.md` — công thức máy quay, bảng cỡ cảnh, bố cục khung dọc, góc nghiêng.
- `references/04-dien-xuat.md` — 3 lớp diễn xuất, **23 nét mặt**, **7 khẩu hình tiếng Việt**, 5 lỗi diễn xuất.
- `references/05-am-thanh-phu-de.md` — nhịp đọc, khoảng lặng, nhạc, hai loại tiếng động, phụ đề.
- `references/06-so-loi.md` — **sổ 30 lỗi** (triệu chứng → nguyên nhân → phát hiện → sửa) + nhật ký mở.
- `references/07-qa-do-luong.md` — bộ 12 chỉ số, thang điểm 10 mục, cách tính điểm, chống tự lừa.
- `references/08-boi-canh-tai-nguyen.md` — địa điểm, vật liệu theo vùng, nhân vật, mô hình AI, vệ sinh tài nguyên.
- `references/09-ban-giao.md` — giao thức bàn giao, cấu trúc thư mục, 3 câu hỏi bắt buộc.
- `templates/du-an-digest.md`, `templates/shot-card.csv`.
- `TAT-CA-TRONG-MOT-TEP.md` — bản gộp toàn bộ gói vào một tệp, để dán vào chat khi không đọc được thư mục.
- `roblox-story-video.skill` — zip của gói.

### Đã **bỏ** khỏi gói (và vì sao)
Toàn bộ phần **vận hành Roblox Studio**, vì nó thuộc về môi trường chứ không thuộc về tác phẩm, và nó thay đổi
theo phiên bản Studio: kết nối MCP và danh sách công cụ; mã phiên Studio; quyền tải asset và các nút bật quyền;
tuỳ chọn chia sẻ dữ liệu với Roblox; trình giả lập thiết bị và cách xuất khung dọc; đo FPS trước khi quay;
chống sleep màn hình; cửa sổ che khuất làm giảm ưu tiên vẽ; các lệnh/kết quả cụ thể của công cụ.
→ Nếu cần, phần đó nên nằm trong **tài liệu riêng của môi trường** (`../tai-lieu-moi-truong/so-tay-chuyen-gia-roblox-film.md`),
không nằm trong gói đặc tả tác phẩm.

### Đã **giữ lại có chủ đích** (dù có vẻ "kỹ thuật")
- Khung lặp, khung màu lạ/marker, tỷ lệ 9:16: đây là **thuộc tính của file giao**, kiểm được trên sản phẩm.
- Tiếp đất bằng raycast, quy ước mặt trước −Z, khoá vị trí: đây là **lỗi nhìn thấy trong hình**, không phải thao tác.
- Ghi thuộc tính lỗi làm chết cả hàm nét mặt: đây là **nguyên nhân gốc của một lỗi hình ảnh**, và cách chặn
  (`pcall` từng phép ghi) là kiến thức dùng lại được ở mọi công cụ.

### Đã **thêm** so với nguồn
- Công thức quang học cho khung 9:16 và công thức đặt mắt ở 40% (`y_target = y_mắt − 0,140·d`) [SUY LUẬN].
- Bảng 23 nét mặt có "chuyển tự nhiên từ nét nào" (bản gốc chỉ nêu con số 23).
- 7 khẩu hình tiếng Việt ánh xạ theo nhóm nguyên âm, kèm cách sinh từ `words.json` (bản gốc chỉ nêu con số 7).
- Cách hiệu chỉnh từ/phút cho tiếng Việt (con số 188 từ/phút là của tiếng Anh).
- Đặc tả nghiệm thu A1–H5 và mẫu báo cáo QA.

### Câu hỏi còn mở (cần đo mới trả lời được)
1. Từ/phút thật của giọng đọc tiếng Việt trong dự án là bao nhiêu? (ảnh hưởng trực tiếp tới số từ/kịch bản)
2. Tỷ lệ cỡ cảnh thật của bản mẫu tiếng Việt có giống 40% trung / 2% cận không?
3. Ngưỡng "mức sống của khung" của bản mẫu, đo bằng bộ 12 chỉ số trong `07`, là bao nhiêu?
4. Có cần một bộ đo chạy được (script) kèm gói này không? (hiện gói chỉ có đặc tả cách đo)
