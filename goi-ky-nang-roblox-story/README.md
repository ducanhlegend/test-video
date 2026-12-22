# GÓI KỸ NĂNG — VIDEO KỂ CHUYỆN KIỂU ROBLOX (bản đóng gói)

**Phiên bản:** 1.0 · **Ngày:** 2026-12-22 · **Ngôn ngữ:** tiếng Việt
**Dùng cho:** bất kỳ AI nào (Claude, trợ lý khác, hoặc AI nối với Roblox Studio) cần tiếp tục làm
video kể chuyện hoạt hình khối kiểu Roblox, dọc 9:16, ngôi thứ nhất, kinh dị/kịch tính nhưng kết thúc có hậu.

Đây là bản **đã lọc bỏ toàn bộ phần vận hành Roblox Studio** (kết nối MCP, mã phiên, quyền asset, trình giả lập
thiết bị, đo FPS, chống sleep…). Những thứ đó thuộc về *môi trường*, không thuộc về *tác phẩm*, và chúng đổi
theo phiên bản Studio. Gói này chỉ giữ những gì quyết định video có đúng chuẩn hay không.

---

## 1. Trong gói có gì

| Tệp | Nội dung | Đọc khi |
|---|---|---|
| `SKILL.md` | Bản mệnh lệnh cho AI: vai trò, 10 luật cứng, quy trình 9 bước có cổng duyệt | **Luôn đọc đầu tiên** |
| `references/00-mot-trang.md` | Một trang duy nhất: mọi con số + 10 luật + 5 lần kiểm | Cần tra nhanh |
| `references/01-dac-ta-yeu-cau.md` | Đặc tả yêu cầu: MUST/SHOULD, có ngưỡng đo được cho từng mục | Nghiệm thu, duyệt bản cắt |
| `references/02-kich-ban.md` | Luật kịch bản: số đo, cấu trúc 12 phần, giọng kể, gieo–gặt, điều cấm | Bước 1–2 |
| `references/03-may-quay-bo-cuc.md` | Công thức máy quay, bảng cỡ cảnh, bố cục khung dọc, góc nghiêng, cắt trên chữ | Bước 5 |
| `references/04-dien-xuat.md` | 3 lớp diễn xuất, 23 nét mặt, 7 khẩu hình tiếng Việt, lỗi diễn xuất | Bước 5–7 |
| `references/05-am-thanh-phu-de.md` | Nhịp đọc, khoảng lặng, nhạc, SFX, phụ đề | Bước 3, 8 |
| `references/06-so-loi.md` | Sổ lỗi: triệu chứng → nguyên nhân → cách phát hiện → cách sửa | Khi có gì đó sai |
| `references/07-qa-do-luong.md` | Bộ đo, ngưỡng, thang điểm 10 mục, cách chấm trung thực | Bước 9 |
| `references/08-boi-canh-tai-nguyen.md` | Bối cảnh, vật liệu theo vùng, tài nguyên, máy tạo mô hình AI | Bước 6 |
| `references/09-ban-giao.md` | Giao thức bàn giao: cách mở phiên mới và tiếp tục đúng chỗ | Mở chat mới |
| `templates/du-an-digest.md` | Mẫu "tóm tắt dự án" để dán vào chat mới | Mỗi phiên mới |
| `templates/shot-card.csv` | Lược đồ shot card + 3 dòng ví dụ | Bước 5 |
| `CHANGELOG.md` | Lịch sử phiên bản, nguồn gốc từng con số | Khi muốn sửa gói |

Hai bản đóng gói để chuyển đi:
- `roblox-story-video.skill` — zip của chính thư mục này (dùng khi cần đưa cả gói vào một công cụ).
- `TAT-CA-TRONG-MOT-TEP.md` — toàn bộ gói trong **một tệp duy nhất** (~200 KB), để dán vào một cuộc trò chuyện
  mới khi công cụ không đọc được thư mục.

---

## 2. Cách dùng trong một cuộc trò chuyện mới

**Nếu AI đọc được tệp:** đưa cả thư mục (hoặc file `.skill`) và nói:
> "Đọc `SKILL.md`, rồi đọc `references/00-mot-trang.md`. Đây là dự án tôi đang làm: (dán `templates/du-an-digest.md`
> đã điền). Đừng làm lại các bước đã duyệt. Hỏi tôi tối đa 3 câu trước khi làm."

**Nếu AI chỉ đọc được văn bản:** dán `references/00-mot-trang.md` + `SKILL.md` + digest. Ba khối đó đủ để
tiếp tục mà không mất chuẩn.

**Nếu AI nối trực tiếp với Roblox Studio:** vẫn đưa gói này. Nó không nói cách bấm nút, nhưng nó nói **cảnh
phải trông thế nào, máy quay đặt ở đâu, nhân vật diễn ra sao, và lỗi nào phải kiểm** — đó mới là phần khó.

---

## 3. Ba tầng độ tin cậy của số liệu (giữ nguyên khi bạn sửa gói)

| Nhãn | Nghĩa | Cách dùng |
|---|---|---|
| **[KỂ]** | Số do tác giả một video phân tích công bố (phân tích 37.000 khung, 718 cảnh của 6 video tham chiếu). Chưa kiểm chứng độc lập. | Dùng làm **giả thuyết mặc định**, sẵn sàng chỉnh nếu đo trên máy bạn ra khác |
| **[ĐO]** | Số đo trực tiếp trong quá trình làm dự án này (script, WAV, khung hình) | Tin được, nhưng ghi rõ đo trên mẫu nào |
| **[SUY LUẬN]** | Kết luận kỹ thuật rút ra từ hai loại trên | Có thể sai; nói rõ khi dựa vào nó |
| **[STUDIO]** | Bài học đã trả giá trong chính dự án (âm thanh, khung hình, QA) | Loại đáng tin nhất — giữ nguyên, đừng xoá |

Nguyên tắc: **không bao giờ biến [KỂ] thành luật cứng mà không nói đó là số tham khảo.**

---

## 4. Gói này KHÔNG làm gì

- Không hứa lượt xem. Kênh tham chiếu đạt hơn 10 triệu view **vì câu chuyện**, không vì công cụ.
- Không cho phép chép thế giới, nhân vật, tên, cốt truyện của kênh mẫu. Mọi thứ trong đây là **thước đo nhịp
  và bố cục**, không phải kịch bản để sao.
- Không thay bạn quyết định gu. Nó đưa ngưỡng; bạn là người duyệt.
- Không chứa mã nguồn engine nào. Nếu dự án dùng engine code (Three.js/Remotion) thì gói này là **bản đặc tả**
  để engine phải đáp ứng; nếu dùng Roblox Studio thì nó là **bản đặc tả** để AI dựng cảnh phải theo.

---

## 5. Cách sửa gói (để không mất chất qua thời gian)

1. Mọi thay đổi ghi vào `CHANGELOG.md`: ngày, tệp, dòng, lý do, bằng chứng (một khung hình, một con số).
2. Không xoá bài học, chỉ **chuyển**: `[KỂ]` → `[ĐO]` khi đã tự đo; "đang mở" → "đã đưa vào mặc định" khi đã sửa gốc.
3. Nếu một bài học hoá sai: ghi rõ "bài học X sai, vì Y" thay vì lặng lẽ bỏ.
4. Tăng phiên bản: 1.1 khi thêm bài học, 2.0 khi đổi cấu trúc/quy trình.
