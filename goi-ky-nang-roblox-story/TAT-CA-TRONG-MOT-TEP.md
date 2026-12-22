# GÓI KỸ NĂNG VIDEO KỂ CHUYỆN KIỂU ROBLOX — BẢN GỘP MỘT TỆP (v1.0)

> Tệp này gộp toàn bộ gói để dán vào một cuộc trò chuyện mới mà không cần đọc từng tệp.
> Thứ tự: README → SKILL → 00…09 → templates → CHANGELOG.


<!-- ==================== TỆP: README.md ==================== -->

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


<!-- ==================== TỆP: SKILL.md ==================== -->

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


<!-- ==================== TỆP: references/00-mot-trang.md ==================== -->

# MỘT TRANG — mọi con số cần nhớ

> In ra, dán lên tường. Nếu chỉ đọc được một tệp trong gói này, đọc tệp này.
> Nhãn: [KỂ] = tác giả video phân tích công bố (chưa kiểm chứng độc lập) · [ĐO] = đo trong dự án · [SUY LUẬN] = kết luận kỹ thuật.

## Kịch bản
| Chỉ số | Mục tiêu |
|---|---|
| Độ dài | **370–435 từ** ≈ 2 phút (tiếng Anh 188 từ/phút) [KỂ]; **tiếng Việt: đo từ/phút trên WAV của chính bạn rồi tính lại** |
| Số câu | 49–68 |
| Câu trung vị | 5–7 từ |
| Câu dài nhất | 16–25 từ (chỉ 1–2 câu) |
| Câu ≤ 4 từ | 22–41% |
| Câu mở bằng "Và/And" | 4–13% |
| Lượt thoại trong ngoặc kép | 0–9 |
| Cú ngoặt | ở **34–43%** thời lượng |
| Câu cuối | 4–14 từ, **gọi lại** một chi tiết ở đầu truyện |
| Cấu trúc | 12 phần (xem `02-kich-ban.md`) |

## Máy quay & dựng
| Chỉ số | Mục tiêu |
|---|---|
| Cảnh trung bình | **1,4–1,6 s** [KỂ] |
| Cảnh dài nhất | **< 4 s** (p95) [KỂ] |
| Cảnh có máy quay chuyển động | **93–96%** [KỂ]; tối thiểu tự đặt: 90% |
| Đường cong tốc độ | **Linear**, không ease [KỂ] |
| FOV dọc | **65–75°** (mặc định 70) [KỂ] |
| Mắt nhân vật | **~40%** chiều cao khung từ mép trên [KỂ] |
| Cảnh trung | **~40%** tổng số cảnh [KỂ] |
| Cảnh cận | **~2%** — chỉ cho câu chốt [KỂ] |
| Góc nghiêng (Dutch) | nhiều cảnh **5–15°**; đặt **bằng số**, không ước lượng [KỂ] |
| Câu chốt | **giật vào 25–40% trong 4–6 khung**, không đẩy từ từ [KỂ] |
| Số bối cảnh | **≥ 6** địa điểm cho 2 phút |
| Vật trang trí | ≥ 2 prop trong mọi cảnh > 1,5 s |

## Công thức (studs, θv = FOV dọc)
```
H = 2·d·tan(θv/2)              θv=70° → H ≈ 1,400·d      (chiều cao khung tại khoảng cách d)
d = h_chủ_thể / (p · 1,400)    p = tỷ lệ chiều cao khung chủ thể chiếm
Mắt ở 40%  →  y_target = y_mắt − 0,140·d
Push-in    →  d_cuối = d_đầu · (1 − p/100)
FOV ngang 9:16 →  θh = 2·atan(tan(θv/2)·9/16)    θv=70° ⇒ 43,5°
```
Nhân vật Roblox chuẩn: cao **5,2 studs**, mắt **4,6–4,8**.

| Cỡ cảnh | Chủ thể chiếm | d |
|---|---|---|
| Rộng | 20–30% | 12–19 |
| **Trung** | **45–60%** | **6,2–8,3** |
| Cận | 85–95% | 3,9–4,4 |
| Chi tiết | vật ~50% | tuỳ vật |

## Diễn xuất
- 3 lớp: **tư thế/cử chỉ** → **hướng nhìn/đầu** → **nét mặt/khẩu hình**.
- Đầu: clamp yaw **±70°** (quá là thấy ót), vai xoay thêm ≤ 20°.
- **23 nét mặt**, **7 khẩu hình tiếng Việt** (xem `04-dien-xuat.md`).
- Mọi thay đổi neo vào **chỉ số từ**; chuyển nét mặt trong **4–6 khung**.

## Âm thanh & phụ đề
- Nhịp đọc chuẩn: **188 từ/phút** (tiếng Anh) [KỂ]; khoảng lặng trung vị **≤ 0,36 s** [KỂ].
- Nhạc đặt **–7 dB** dưới giọng; không bao giờ lấn giọng.
- Phụ đề **sinh từ chính danh sách từ đã căn giờ**, không lấy từ nhận dạng tự động.
- Phụ đề ở đáy khung; **không đè mặt**; kiểm dấu tiếng Việt, tên riêng, chữ bị cắt.

## Đầu ra
- **9:16 dọc** (1080×1920, hoặc 720×960 khi dựng nháp), 30 fps.
- **0 khung lặp**, **0 khung marker/màu lạ**, **0 giao diện** trong hình.
- Đúng tỷ lệ và độ phân giải người dùng yêu cầu, đã kiểm bằng file thật.

## 5 lần kiểm bắt buộc trước khi giao
1. **Chân**: mọi nhân vật chạm đúng mặt đứng thật (kể cả sàn hiên) — lệch = 0.
2. **Mặt**: đủ sáng, đọc được trên màn hình điện thoại, không bị phụ đề che.
3. **Khung cuối của mọi cận cảnh**: vẫn thấy trọn đầu, không cắt trán.
4. **Quét toàn phim**: khung lặp, khung màu lạ, UI, vật thể quay lưng.
5. **Đo lại chính mình bằng đúng cây thước đo bản mẫu** → hiệu số = danh sách việc cần sửa.

> Câu duy nhất của tác giả video mà tôi coi là quan trọng nhất: **đừng chỉ đo video gốc — đo cả video của mình
> bằng đúng cách đó; chỗ nào khác nhau, đó chính là danh sách việc cần sửa.**


<!-- ==================== TỆP: references/01-dac-ta-yeu-cau.md ==================== -->

# ĐẶC TẢ YÊU CẦU — nghiệm thu một video kể chuyện kiểu Roblox

Cách dùng: mỗi mục dưới đây là một **điều kiện**. `MUST` = thiếu là không giao được. `SHOULD` = thiếu thì phải nói rõ
lý do. Cột "cách kiểm" là bắt buộc — một yêu cầu không kiểm được thì không phải yêu cầu, chỉ là mong muốn.

---

## A. Câu chuyện

| # | Mức | Yêu cầu | Cách kiểm |
|---|---|---|---|
| A1 | MUST | Ngôi thứ nhất ("tôi"), người kể là một đứa trẻ/biến thể của nó, giọng bình thản kể chuyện phi lý | Đọc 3 câu đầu: có "tôi" và có luật lạ của thế giới chưa? |
| A2 | MUST | **3 giây đầu** đã đặt được luật của thế giới hoặc một tình huống bất thường | Đọc câu 1 thành tiếng; người nghe phải hỏi được "sao lại thế?" |
| A3 | MUST | Có **một luật/cấm** rõ, đủ ngắn để viết lên biển | Trích ra thành 1 câu ≤ 12 từ |
| A4 | MUST | Người kể có **một đặc điểm xấu nhất** — và chính nó cứu mọi người ở cuối | Đánh dấu 2 chỗ: chỗ giới thiệu và chỗ phát huy |
| A5 | MUST | **Gieo–gặt**: mọi chi tiết lạ ở 1/3 đầu đều quay lại ở 1/3 cuối | Lập bảng 2 cột; mọi dòng trái phải có dòng phải |
| A6 | MUST | Cú ngoặt ở **34–43%** thời lượng [KỂ]; trước đó là hiện tại, sau đó là quá khứ liên tục | Tính theo giây trên WAV |
| A7 | MUST | Kết thúc **có hậu**, không ai bị trừng phạt; kẻ bắt nạt được cứu và trở thành bạn | Đọc 5 câu cuối |
| A8 | MUST | Câu cuối **4–14 từ**, gọi lại chi tiết đầu truyện (callback) | Đếm từ, chỉ ra chi tiết được gọi |
| A9 | MUST | Nguyên bản: không trùng 5 từ liên tiếp nào với bản mẫu; không dùng lại thế giới/tên/quyền năng của mẫu | So bằng script (so khung 5 từ) |
| A10 | SHOULD | 0–9 lượt thoại, mỗi lượt ngắn, ít nhất một lượt chỉ 1 từ và nó "đắt" | Đếm dấu ngoặc kép |
| A11 | SHOULD | Gia đình là mỏ neo cảm xúc (ông/bà/bố/mẹ để lại một câu nói hoặc một vật) | Tìm câu nói đó |
| A12 | SHOULD | Số đếm tròn và lớn, được lặp lại ("300 năm", "100 bước") | Đếm số xuất hiện ≥ 2 lần |

## B. Kịch bản & nhịp

| # | Mức | Yêu cầu | Cách kiểm |
|---|---|---|---|
| B1 | MUST | 370–435 từ cho ~2 phút (tiếng Anh); **tiếng Việt: hiệu chỉnh theo phép đo từ/phút của chính bạn** | Đếm từ; đo WAV |
| B2 | MUST | 49–68 câu; trung vị 5–7 từ; dài nhất 16–25 từ | Script thống kê |
| B3 | MUST | Câu ≤ 4 từ chiếm 22–41% | Script thống kê |
| B4 | SHOULD | Câu mở bằng "Và" 4–13%; đoạn song song 2–3 vế để dựng thế giới | Script thống kê |
| B5 | MUST | Từ ngữ đời thường, không từ hoa mỹ; không giải thích thay cho hình ảnh | Đọc thành tiếng, chỗ nào vấp là chỗ đó sai |
| B6 | MUST | Không kể lại điều hình ảnh đã nói rõ | So từng cảnh với lời |

## C. Hình ảnh & bố cục

| # | Mức | Yêu cầu | Cách kiểm |
|---|---|---|---|
| C1 | MUST | Khung dọc 9:16; chủ thể và hành động nằm trong vùng an toàn, chừa đáy cho phụ đề | Xem 5 khung bất kỳ |
| C2 | MUST | Mắt nhân vật ~40% chiều cao khung (38–43%) | Đo trên khung |
| C3 | MUST | ≥ 6 địa điểm trong 2 phút; mỗi địa điểm mở bằng cảnh rộng hoặc cao | Liệt kê bối cảnh |
| C4 | MUST | Khung không trống: có hậu cảnh có kết cấu, ≥ 2 prop trong cảnh > 1,5 s, đám đông 2–3 lớp nếu có | Đếm |
| C5 | MUST | Mọi vật thể đúng hướng (quy ước: **mặt trước nhìn về −Z**), không xuyên nhau, không lơ lửng | Ảnh kiểm trước khi quay |
| C6 | MUST | Không logo, chữ, watermark, giao diện, vật đánh dấu lọt vào hình | Quét toàn phim |
| C7 | MUST | Ánh sáng: mặt và hành động đọc được trên điện thoại; cảnh tối không thành đen kịt | Xem trên màn hình nhỏ, độ sáng 50% |
| C8 | SHOULD | Góc chéo (Dutch) xuất hiện tự nhiên, đặt bằng số (5–15°) | Đo đường chân trời |

## D. Diễn xuất

| # | Mức | Yêu cầu | Cách kiểm |
|---|---|---|---|
| D1 | MUST | Không ai giữ một nét mặt bất động suốt cảnh | Xem 5 cảnh liên tiếp, đếm số lần đổi nét mặt |
| D2 | MUST | Nét mặt đổi **trên từ tạo ra nó**, không đổi giữa câu | Đối chiếu shot card với khung |
| D3 | MUST | Người nói mấp máy theo từng chữ; người nghe có phản ứng | Xem cảnh có thoại |
| D4 | MUST | Đầu không quay quá 70° (không thấy ót); tay không vung ngược chiều | Kiểm khung cuối mỗi cú quay đầu |
| D5 | MUST | Đi/chạy có dịch chuyển thật, tốc độ khớp quãng đường, không trượt bánh | Đếm bước/giây so với bản mẫu |
| D6 | MUST | Chân chạm đúng mặt đứng thật (kể cả sàn hiên); lệch = 0 | Raycast + ảnh kiểm |

## E. Máy quay & dựng

| # | Mức | Yêu cầu | Cách kiểm |
|---|---|---|---|
| E1 | MUST | Cảnh trung bình 1,4–1,6 s; p95 < 4 s | Đo bằng frame-diff |
| E2 | MUST | ≥ 90% cảnh có máy quay chuyển động (mục tiêu 93–96%) | Đo chuyển động nền |
| E3 | MUST | Chuyển động **đều** (Linear), không ease-in/out | Xem 3 cảnh: tốc độ có đổi giữa cảnh không? |
| E4 | MUST | Cắt trên chữ (đầu từ/mệnh đề), không cắt giữa từ | So mốc cắt với danh sách từ |
| E5 | MUST | Câu chốt có cú giật nhanh 25–40% trong 4–6 khung | Đếm khung |
| E6 | MUST | Không cảnh nào quá 4 s mà không có lý do kể chuyện | Liệt kê cảnh dài + lý do |
| E7 | SHOULD | Cảnh cận chỉ ~2% tổng số; không lạm dụng | Đếm |

## F. Phụ đề

| # | Mức | Yêu cầu | Cách kiểm |
|---|---|---|---|
| F1 | MUST | Sinh từ **danh sách từ đã căn giờ** của WAV đã duyệt, không từ nhận dạng tự động | So từng dòng với kịch bản |
| F2 | MUST | Đúng dấu tiếng Việt, đúng tên riêng, không chữ bị cắt | Đọc toàn bộ phụ đề một lượt |
| F3 | MUST | Cụm ngắn có nghĩa (≤ 7 từ/dòng), không che mặt, tương phản tốt trên điện thoại | Xem 5 khung có phụ đề |
| F4 | MUST | Không có phụ đề mồ côi (hiện sau khi tiếng đã hết hoặc trước khi tiếng bắt đầu) | Lệch mỗi dòng ≤ 0,15 s |

## G. Âm thanh

| # | Mức | Yêu cầu | Cách kiểm |
|---|---|---|---|
| G1 | MUST | Giọng rõ, đúng ngôi thứ nhất, đúng cảm xúc; không bị nhạc lấn | Nghe trên loa điện thoại |
| G2 | MUST | Khoảng lặng trung vị ≤ 0,36 s; không có khoảng lặng chết > 1 s giữa các câu | Đo bằng script |
| G3 | MUST | Nhạc **–7 dB** dưới giọng; có chỗ cắt nhạc để tạo khoảng lặng | Nghe + đo |
| G4 | MUST | Tiếng động **theo vật thể trên hình** (mưa → tiếng mưa, lửa → tiếng lửa, vật xuất hiện → tiếng của nó) | Đối chiếu 10 cảnh |
| G5 | SHOULD | Tiếng động "dấu câu" (pop, whoosh, riser, transition) dùng có nhịp, không rải đều vô nghĩa | Nghe 30 giây bất kỳ |
| G6 | MUST | Quyền sử dụng nhạc/SFX là của người dùng; nói rõ điều này khi giao | Ghi trong báo cáo |

## H. Đầu ra & trung thực

| # | Mức | Yêu cầu | Cách kiểm |
|---|---|---|---|
| H1 | MUST | 9:16, độ phân giải đã cam kết, 30 fps | Kiểm metadata file |
| H2 | MUST | 0 khung lặp liên tiếp, 0 khung màu lạ | Script quét |
| H3 | MUST | Không có UI, chuột, thông báo hệ điều hành | Quét toàn phim |
| H4 | MUST | Mọi tuyên bố chất lượng kèm bằng chứng (số đo hoặc khung đã xem) | Đọc lại báo cáo |
| H5 | MUST | Nói rõ phần nào chưa kiểm | Đọc lại báo cáo |

---

## Bảng nghiệm thu một dòng (dán vào báo cáo)

```
A1..A9  [ ]  B1..B6  [ ]  C1..C7  [ ]  D1..D6  [ ]
E1..E6  [ ]  F1..F4  [ ]  G1..G6  [ ]  H1..H5  [ ]
Điểm đo: cảnh TB ___ s | % cảnh động ___ | khung lặp ___ | mắt ___ % | lặng trung vị ___ s
Chưa kiểm: ______________________
```


<!-- ==================== TỆP: references/02-kich-ban.md ==================== -->

# KỊCH BẢN & TIÊU ĐỀ — luật đo được

> Nguồn: phân tích 10 kịch bản mẫu của một kênh dạng "Ở thế giới này…" (8 kịch bản thế giới + 2 kịch bản du hành
> thời gian) [KỂ]. Các con số là **khoảng**, không phải điểm. Đừng viết để khớp số; viết cho hay rồi kiểm số.

---

## 1. Hai dòng kịch bản

| | **Truyện thế giới** (dùng chính cho series này) | Truyện du hành thời gian (dùng khi muốn đổi gió) |
|---|---|---|
| Tiêu đề | Title Case, 3–6 từ, **một emoji ở cuối** | IN HOA, 5–7 từ, kết bằng `...` |
| Mở đầu | "Ở thế giới này, …" | "Tôi" + quá khứ: chuyện gì đã xảy ra với tôi |
| Người kể | một đứa trẻ có **năng lực tệ nhất** hoặc **tật lạ nhất** | người hiện đại lạc vào một thời điểm nổi tiếng |
| Độ dài | 370–435 từ (~2 phút) | 225–246 từ (~75 giây) |
| Kết | giải quyết trọn vẹn + đoạn "Bây giờ…" gọi lại chi tiết đầu truyện | cắt giữa câu, tiêu đề hoàn thành câu đó |

---

## 2. Tiêu đề

- 3–6 từ, 20–33 ký tự, mỗi từ viết hoa, **một emoji duy nhất ở cuối** — emoji phải vẽ ra được **vật trung tâm**
  của truyện (bùn, tuyết, đèn, cửa, vàng…). Không emoji trang trí.
- Thì hiện tại. Tiêu đề **phát biểu luật của thế giới như một sự thật phũ phàng, hoặc một lời cảnh báo**.
  Không nêu tên nhân vật, không nêu cảm xúc, không hỏi.
- Ba dạng đã đo được:
  1. **Luật + hậu quả:** "Bùn Quý Hơn Vàng 🪙"
  2. **Cấm đoán:** "Đừng Đánh Thức Người Tuyết ⛄"
  3. **Nghịch lý:** "Ở Đây Không Ai Dám Ngủ 😴"
- Danh từ phải là thứ một đứa trẻ 7 tuổi biết: biển, lửa, nước, mèo, ma, sao, đá, ngựa, đường, tháp.
- Tiêu đề phải làm người xem hỏi **"nếu… thì sao?"**. Câu đầu của kịch bản trả lời **"thế giới này là gì?"**.

---

## 3. Cấu trúc 12 phần (truyện thế giới)

| # | Phần | Bắt đầu ở | Làm gì | Câu mẫu |
|---|---|---|---|---|
| 1 | **Tiền đề** | 0% | Một câu: luật phép thuật của thế giới, thường kèm mốc thời gian ("cứ mỗi…", "đêm lạnh nhất trong 100 năm") | "Ở thế giới này, …" |
| 2 | **Cách nó vận hành** | 2–6% | Hai–ba ví dụ nhỏ, cụ thể, buồn cười của đời sống dưới luật đó, viết song song | "Bạn thấy đấy, …" |
| 3 | **Luật / giới hạn** | 3–17% | Một luật duy nhất, đủ ngắn để viết lên biển; sẽ quan trọng về sau | "Và chỉ có một luật." |
| 4 | **Chi tiết lạ** | 16–21% | Một thứ hơi sai mà không ai giải thích — mầm của cú ngoặt | "Nhưng chỗ lạ là…" |
| 5 | **Người kể** | 12–27% | Đứa trẻ nhận bản tệ nhất; **ba chi tiết nhỏ, một trong đó sẽ cứu cả làng** | "Tên tôi không quan trọng. Răng tôi mới quan trọng." |
| 6 | **Cái giá** | 27–39% | Cách người khác đối xử: biệt danh chế giễu, trêu chọc; có thể có một đối thủ giỏi hơn (sau này chính là người được cứu) | "Nó gọi tôi là Lạch Cạch. Giờ ai cũng gọi thế." |
| 7 | **Vật kỷ niệm** | 17–40% | Một câu nói của ông/bà/bố/mẹ, hoặc một vật họ để lại. Nói một lần, thật bình thản, chưa ai hiểu | "Ông tôi luôn nói một câu." |
| 8 | **Cú ngoặt** | **34–43%** | Một câu ngắn khởi động biến cố. Từ đây là quá khứ liên tục | "Rồi đến đêm lạnh nhất…" |
| 9 | **Người khác thất bại** | 45–62% | Biến cố; những người mạnh thử, lần lượt thất bại, mỗi lần vì một lý do rõ (thường 3 lần) | "A làm X. Không được. B làm Y. Không được." |
| 10 | **Hiểu lại** | 58–73% | Người kể nhận ra tiền đề thật sự nghĩa là gì; câu kỷ niệm được nói lại **nguyên văn** | "Lúc đó tôi hiểu ra." |
| 11 | **Hành động** | 62–90% | Nhịp hành động ngắn: thử lần đầu chưa đủ, rồi mạnh hơn; từ tượng thanh; bộ ba ("Lên, lên, lên"); đám đông im lặng, rồi một cử chỉ nhỏ | "Cả con phố đứng dưới mưa, nhìn." |
| 12 | **Đoạn kết** | 4–8% cuối | Hiện tại trở lại: cuộc sống mới trong 2–3 câu; **câu cuối là callback 4–14 từ**, lật ngược một chi tiết ở đầu | "Không ai gọi tôi là Lạch Cạch nữa." |

**Luật gieo–gặt:** mọi chi tiết lạ ở 1/3 đầu **phải** quay lại ở 1/3 cuối. Chi tiết không quay lại thì cắt.
Chi tiết ở cuối mà đầu không gieo thì thêm vào đầu.

---

## 4. Giọng kể

- Ngôi thứ nhất, một đứa trẻ, **tỉnh queo**: nói những điều phi lý như sự thật, rồi hạ giọng bằng một chi tiết rất đời.
- Thì: thế giới ở **hiện tại** (phần 1–7) → biến cố ở **quá khứ** (8–11) → đoạn kết **hiện tại**.
- Từ ngữ đời thường và ngắn. Từ dài nhất trong mẫu cũng chỉ cỡ "kẹo bông", "xác tàu".
- **Bộ ba song song** dùng để dựng thế giới và để kể chuỗi thất bại.
- **Số tròn và lớn**, lặp lại: "300 năm", "100 mét", "hàng nghìn cái".
- **Câu cụt để tăng tốc**: "Bùn. Mênh mông bùn." Ở đỉnh điểm.
- **Từ tượng thanh đứng riêng một câu**, mỗi va chạm lớn một lần: "Rắc. Rắc. Rắc."
- **Thoại hiếm và ngắn**; một lượt thoại thường chỉ một từ và nó là cú đấm.
- **Gia đình là mỏ neo cảm xúc** (7/8 mẫu): ông bà, cha mẹ mất đi, bị nghi ngờ, hoặc được chứng minh là đúng.
- **Không ai bị trừng phạt**: kẻ bắt nạt được cứu, kẻ thù cuối cùng chia sẻ với nhau một thứ.
- **Tên riêng**: tên ngắn 1–2 âm tiết cho nhân vật phụ; người kể thường **không có tên**.

---

## 5. Không bao giờ dùng lại (bản quyền nội dung)

Cấm tái sử dụng: thế giới/tiền đề của kênh mẫu; **chuỗi 5 từ liên tiếp** trùng bất kỳ mẫu nào (trừ các cụm
cố định mà chính các mẫu dùng chung); tên riêng của mẫu; các "năng lực/tật" đặc trưng của mẫu.
Khi làm bài tập chép lại để học: **không đăng**, và ghi rõ trong dự án là bài tập, không phải sản phẩm.

---

## 6. Hiệu chỉnh cho tiếng Việt (quan trọng)

Con số **188 từ/phút** là đo trên kịch bản tiếng Anh. Tiếng Việt có mật độ âm tiết khác, nên **phải tự hiệu chỉnh**:

```
1. Ghi thử 30 giây lời đọc của chính bạn (đúng phong cách sẽ dùng).
2. Đếm số từ trong 30 giây đó (từ = đơn vị cách nhau bởi dấu cách).
3. từ/phút = số từ × 2.
4. Số từ cho video 2 phút ≈ (từ/phút) × 2.
```
Ghi kết quả vào đây: **từ/phút của tôi = ______** → **2 phút ≈ ______ từ**.

Với tiếng Việt, các điểm cần chú ý thêm:
- **Dấu thanh** làm câu dài khó đọc hơn: giữ câu trung vị 5–7 từ còn quan trọng hơn bản tiếng Anh.
- Tránh cụm Hán–Việt dài ("sự bất thường", "hiện tượng kỳ dị") — thay bằng từ một âm tiết ("lạ", "kỳ").
- Từ tượng thanh tiếng Việt rất giàu: dùng chúng thay cho tính từ ("rầm", "soạt", "tách", "cọt kẹt").
- Đại từ phải nhất quán: người kể xưng "tôi"; gọi người lớn theo vai (ông, bà, bố, mẹ), không đổi giữa truyện.

---

## 7. Bộ kiểm kịch bản (chạy trước khi trình duyệt)

Xuất bảng này kèm kịch bản; mỗi dòng `LỖI` phải sửa hoặc giải thích:

| Chỉ số | Khoảng chuẩn |
|---|---|
| Số từ | 370–435 (hoặc hiệu chỉnh theo mục 6) |
| Số câu | 49–68 |
| Câu trung vị | 5–7 từ |
| Câu dài nhất | 16–25 từ |
| Câu ≤ 4 từ | 22–41% |
| Câu mở bằng "Và" | 4–13% |
| Lượt thoại | 0–9 |
| Câu cuối | 4–14 từ |
| Chuỗi 5 từ trùng mẫu | **0** |
| Cú ngoặt | 34–43% |
| Gieo–gặt | 100% chi tiết lạ được gặt |

---

## 8. Tiêu chí "ý tưởng có đáng làm không" (tự chấm trước khi viết)

1. Luật của thế giới có **một câu** và gây được một nụ cười hoặc một cái rùng mình?
2. Người kể có **một nhược điểm** mà người đọc thấy buồn cười, và nhược điểm đó **là chìa khoá**?
3. Cú ngoặt có làm **hiểu lại** tiền đề (không phải "hoá ra có ma")?
4. Kết thúc có **làm ấm** người xem mà không cần ai chết?
5. Có ít nhất **một hình ảnh** mà bạn nhớ sau khi đọc xong (một cái bảng giá, một cái khăn đỏ, một hàng tuyết)?


<!-- ==================== TỆP: references/03-may-quay-bo-cuc.md ==================== -->

# MÁY QUAY & BỐ CỤC — khung dọc 9:16

> Số liệu gốc: 93–96% cảnh có máy quay chuyển động; cảnh trung bình ~1,5 s; gần như không cảnh nào > 4 s;
> chuyển động **đều rồi cắt**; ống kính gần bằng mặc định (không góc hẹp kiểu phim); mắt nhân vật ~40% từ mép trên;
> cảnh trung ~40%; cảnh cận ~2%; cảnh chéo phổ biến, sai số góc trung bình 11° trước khi sửa, còn 0,3° sau khi sửa;
> câu chốt thì **giật vào thật nhanh** chứ không đẩy từ từ [KỂ].

---

## 1. Công thức nền

Đơn vị: **studs**. Nhân vật khối chuẩn cao **5,2**; mắt ở **4,6–4,8**; sàn `y = 0`.

```
θv  = FOV DỌC (Roblox: Camera.FieldOfView là FOV dọc), chuẩn 65–75°, mặc định 70°

H   = 2 · d · tan(θv/2)                     chiều cao khung tại khoảng cách d
      θv = 70°  →  H ≈ 1,400 · d

d   = h_chủ_thể / (p · 2·tan(θv/2))          p = tỷ lệ chiều cao khung chủ thể chiếm

Mắt ở 40% từ mép trên  ⇔  mắt cao hơn tâm khung 10%:
      y_target = y_mắt − 0,10 · H = y_mắt − 0,140 · d      (θv = 70°)

Push-in Linear:   d_cuối = d_đầu · (1 − p/100)
Roll:             CFrame.lookAt(pos, target) * CFrame.Angles(0, 0, rad(roll))

FOV NGANG của khung 9:16:   θh = 2·atan( tan(θv/2) · 9/16 )
      θv = 70°  →  θh ≈ 43,5°
```

**Việc đầu tiên phải làm ở mỗi dự án (2 phút):** đặt máy ở `d = 7`, `θv = 70`, nhân vật 5,2 studs → nhân vật phải
chiếm ≈ 53% chiều cao khung. Nếu lệch, ghi lại hệ số thật của place và dùng hệ số đó cho mọi shot card.

---

## 2. Bảng cỡ cảnh

| Cỡ | Chủ thể chiếm | d (studs) | Dùng cho | Bẫy |
|---|---|---|---|---|
| **Rộng (WIDE)** | 20–30% | 12–19 | Mở một địa điểm mới; đám đông; bối cảnh | Khung trống — phải có tiền cảnh |
| **Trung (MED)** | 45–60% | 6,2–8,3 | **Xương sống của phim** | Tay/thân che mặt |
| **Cận (CU)** | 85–95% | 3,9–4,4 | Câu chốt, nét mặt quan trọng | Cắt trán ở **khung cuối** khi có push-in |
| **Đại cận (DETAIL)** | vật ~50% | tuỳ vật | Bàn tay, ổ khoá, bảng giá, chân | Vật quay lưng / mất nét |

**Tỷ lệ phân bổ mục tiêu:** trung ~40%, rộng ~35%, đại cận ~20%, cận ~2–5%.
Với khung dọc, hạ tỷ lệ rộng xuống một chút nếu bối cảnh nghèo — khung dọc phạt cảnh rộng trống nặng hơn khung ngang.

---

## 3. Chuyển động máy quay

| Kiểu | Làm gì | Khi dùng | Ghi trong shot card |
|---|---|---|---|
| **Dolly in** | giảm d, đều | Mặc định cho gần như mọi cảnh | `move_from`, `move_to`, Linear |
| **Dolly out** | tăng d | Khi muốn phơi bày bối cảnh/đám đông | như trên |
| **Lia ngang (pan)** | dịch ngang, giữ hướng | Theo nhân vật đi ngang; quét bối cảnh | tốc độ studs/giây |
| **Đi theo (track)** | dịch cùng nhân vật, giữ cỡ cảnh | Người đi bộ/chạy | khớp tốc độ nhân vật |
| **Nâng/hạ** | đổi độ cao | Mở cảnh, kết cảnh | độ cao đầu/cuối |
| **Cú giật (punch)** | 25–40% trong **4–6 khung** | **Câu chốt** | `punch: 4-6f` |

**Luật tốc độ:** Linear. Không `EasingStyle` mềm, không tăng–giảm tốc trong một cú máy.
Đây là chỗ **ngược với hầu hết hướng dẫn điện ảnh trên mạng** — và là chỗ đo được rõ nhất [KỂ].

**Biên độ tự đặt (từ bài học của chính dự án):** push-in **15–25%** cho cảnh thường; **≤ 8%** cho cận cảnh
(nếu không, khung cuối sẽ kết thúc ở phần thân).

---

## 4. Bố cục khung dọc

1. **Mắt 40% từ trên** (38–43%). Không dùng 1/3 cổ điển — đáy khung đã bị phụ đề chiếm.
2. **Vùng an toàn:** 8–10% trên đỉnh (tai thỏ + tên kênh), 20–25% đáy (phụ đề + nút tương tác).
3. **Đường chân trời** đặt cao hoặc thấp, **không cắt ngang cổ** nhân vật.
4. **Không để nửa dưới trống**: đặt tiền cảnh (hàng rào, thùng, bàn thấp) ở 25% dưới khung.
5. **Hai nhân vật trong khung dọc:** xếp **theo chiều sâu** (một trước, một sau, lệch vai), không đứng ngang hàng.
   Khung ngang chỉ 43,5° nên hai người đứng cạnh nhau rất dễ mất vai.
6. **Cảnh cận:** chừa 8–10% phía trên đầu; kiểm **khung cuối** của cú push-in.

---

## 5. Dàn cảnh (staging) — ba luật chống "sân khấu phẳng"

1. **Không bao giờ** để hai nhân vật ngồi/đứng hai bên một cái bàn, máy quay nhìn ngang. Đó là dàn cảnh sân khấu,
   và nó giết cảm giác điện ảnh ngay lập tức.
2. Trình tự chuẩn cho một cuộc đối thoại: **qua vai → cận cảnh → hai-shot chính diện, bàn đặt thấp trong khung**.
3. **Một góc thấp** dành riêng cho mối đe doạ. **Góc cao** dành cho bản đồ, đám đông, sự nhỏ bé.
   Không dùng góc thấp cho nhân vật chính trong cảnh bình thường.

---

## 6. Góc nghiêng (Dutch) — đặt bằng số

```
roll ∈ [−15°, −5°] ∪ [+5°, +15°]      âm = nghiêng trái
camera.CFrame = CFrame.lookAt(pos, target) * CFrame.Angles(0, 0, math.rad(roll))
```
- Ghi `roll = 0` **rõ ràng** cho cảnh thẳng. Để trống = "tuỳ" = sẽ lệch.
- Mục tiêu sai số sau khi sửa: **≤ 0,5°** so với ý đồ (bản mẫu từng lệch 11° khi làm bằng mắt [KỂ]).
- Cách đo: chiếu đường chân trời/đường thẳng đứng trong khung và tính góc; hoặc ghi log `roll` thực tế mỗi khung.

---

## 7. Cắt trên chữ

- Mốc cắt = **chỉ số từ** trong danh sách từ đã căn giờ, không phải giây.
- Ưu tiên cắt ở: đầu câu, đầu mệnh đề, **từ tạo ra hình ảnh**, và từ chốt.
- Không cắt giữa một từ đang đọc; không để hình đổi *sau* khi từ đã nói xong (trễ cảm giác).
- Cảnh dài hơn 2,5 s phải có **ít nhất hai** lý do để đứng lâu: hành động tiếp diễn, hoặc thông tin cần thời gian.

---

## 8. Ánh sáng phục vụ khung dọc

| Bối cảnh | Luật |
|---|---|
| Ban ngày | Có **sương mờ nhẹ** và trời xanh — trời sạch không sương trông phẳng hơn bản mẫu. Nắng chiếu từ **phía máy quay** để mặt có khối. |
| Hoàng hôn | Cần mây và một nguồn sáng từ phía máy quay; nếu không sẽ ra xám bẹt. |
| Đêm | **Không để mặt tối đen.** Đèn điểm có chủ đích + một nguồn phụ 30–40%. Tránh đen tuyệt đối ở vùng da. |
| Lửa / nến | Giảm cường độ để không bùng thành đĩa trắng; thêm khói/sương nhẹ phía trên. |
| Kết phim | Đừng để "trời sáng trưng": dùng **chiều muộn** (sáng ấm, phơi hơi thấp) để giữ được cảm giác đi lên của câu chuyện. |

Luôn kiểm bằng cách xem **một khung trên màn hình điện thoại ở độ sáng 50%** — đây là điều kiện khán giả thật.

---

## 9. Shot card — lược đồ tối thiểu

| Cột | Nghĩa |
|---|---|
| `id` | thứ tự dựng (`01a`, `01b`…) |
| `cue_word` | chỉ số từ đầu tiên của cảnh (đếm từ 0) — **mốc cắt** |
| `dur` | độ dài mục tiêu (1,4–1,6 s) |
| `set`, `subject`, `shot` | bối cảnh, chủ thể, cỡ cảnh |
| `cam_pos`, `cam_target` | toạ độ máy và điểm nhìn (studs) |
| `fov`, `roll` | số, không để trống |
| `move`, `move_from`, `move_to` | Linear |
| `act` | `tư thế@word; gaze@word; face@word` |
| `sfx`, `sub` | âm thanh neo theo từ; phụ đề của cảnh |
| `fix`, `check` | lỗi đã biết của cảnh này; điều phải kiểm sau khi quay |

Mẫu điền sẵn: `templates/shot-card.csv`.

---

## 10. Lỗi máy quay thường gặp (tóm tắt; chi tiết ở `06-so-loi.md`)

| Triệu chứng | Nguyên nhân | Sửa |
|---|---|---|
| Phim "phẳng", không có sức sống | cảnh tĩnh, ít cắt | push-in 15–25% mọi cảnh; cắt thêm ở mệnh đề |
| Cảnh cận mất trán | push-in quá tay trên cận | push ≤ 8% ở cận; kiểm khung **cuối** |
| Nhìn chóng mặt | đổi tốc độ giữa cú máy, rung quá nhiều | Linear; rung chỉ ở va chạm |
| Không thấy ai ở đâu | cảnh rộng trống, không có tiền cảnh | thêm tiền cảnh + người ở xa |
| Góc nghiêng "lệch kiểu gì đó" | đặt bằng mắt | ghi số `roll`, đo lại |
| Hai người dính nhau | đứng ngang hàng trong khung hẹp | xếp theo chiều sâu |


<!-- ==================== TỆP: references/04-dien-xuat.md ==================== -->

# DIỄN XUẤT — biến nhân vật khối thành diễn viên

> Bài học gốc: bản đầu nhân vật "cứ đứng đó, cười cười, như con búp bê". Bản mẫu thì **lúc nào cũng làm gì đó**:
> chống nạnh, quay đầu nhìn người kia, đổi nét mặt **đúng lúc nói chữ quan trọng** [KỂ].
> Bốn vòng thử mới ra: (1) không có gì động đậy → (2) quay đầu quá tay, thấy cả ót → (3) bố ngồi trên ghế,
> tay vung ngược chiều → (4) mới ổn. Bốn lỗi đó nằm ở mục 5 dưới đây.

---

## 1. Ba lớp, làm đúng thứ tự

| Lớp | Nội dung | Sai thì trông thế nào | Chống bằng |
|---|---|---|---|
| **1. Tư thế & cử chỉ** | chống nạnh, dang tay, chỉ, nắm cửa, cúi xuống, lùi lại | "búp bê", hoặc tay vung ngược chiều | kiểm 1 khung cho mỗi cử chỉ mới, trước khi quay |
| **2. Hướng nhìn & đầu** | nhìn người đối diện, nhìn vật, nhìn máy quay | thấy cả ót; mắt nhìn xuyên người | clamp góc (mục 4) |
| **3. Nét mặt & khẩu hình** | 23 nét mặt, 7 khẩu hình tiếng Việt | mặt đơ, mặt "đeo mặt nạ", miệng nhấp nháy giả | bảng nét mặt + đổi trên đúng chữ |

Không làm lớp 3 khi lớp 1–2 còn sai: nét mặt đẹp trên một tư thế sai vẫn là sai.

---

## 2. Nguyên tắc diễn

1. **Không ai giữ một nét mặt suốt cảnh.** Người đang nghe cũng phải phản ứng.
2. **Đổi nét mặt trên đúng từ tạo ra nó**, không đổi giữa câu, không đổi trước.
   Ví dụ: câu "Bùn quý hơn vàng" → nét "khinh bỉ" bật ở từ "bùn", nét "thèm khát" ở từ "vàng".
3. **Cử chỉ bắt đầu trên một từ**, không bắt đầu giữa khoảng lặng.
4. **Chuyển nét mặt trong 4–6 khung** (0,13–0,2 s). Nhanh hơn = giật; chậm hơn = người máy.
5. **Mọi nhân vật chớp mắt** tự động; mắt không chớp là dấu hiệu rõ nhất của "đồ giả".
6. **Mắt nhìn vào thứ đang nói tới**, rồi quay về người đối diện trong khoảng 3–6 khung.
7. **Cơ thể không bao giờ hoàn toàn đối xứng**: lệch vai, lệch trọng tâm 3–8°, một tay thấp hơn tay kia.
8. **Đứng yên thì phải có lý do**: nghe, chờ, sợ. Còn lại thì phải có chuyển động nhỏ (thở, xoay người, nhìn).

---

## 3. Bộ 23 nét mặt

Dùng như một từ điển: mỗi nét mặt có **khi nào dùng** và **chuyển từ nét nào** là tự nhiên nhất.
Đặt tên file/thuộc tính theo đúng các mã dưới đây để dữ liệu dự án khớp với tài liệu.

| # | Mã | Nghĩa | Dùng khi | Chuyển tự nhiên từ |
|---|---|---|---|---|
| 1 | `neutral` | bình thường | mặc định, người nghe | mọi nét |
| 2 | `neutralTalk` | nói bình thường (miệng động) | người kể, câu dẫn | neutral |
| 3 | `listen` | nghe, hơi căng | khi người khác nói câu quan trọng | neutral |
| 4 | `curious` | tò mò | phát hiện chi tiết lạ | listen, neutral |
| 5 | `surprise` | giật mình | có tiếng động, có vật xuất hiện | neutral, curious |
| 6 | `fear` | sợ | mối đe doạ đã lộ diện | surprise, worry |
| 7 | `terror` | hoảng loạn | đỉnh điểm — **dùng 1 lần/phim** | fear |
| 8 | `worry` | lo lắng | dấu hiệu xấu đầu tiên | neutral, listen |
| 9 | `sad` | buồn | mất mát, bị chế giễu | neutral, worry |
| 10 | `cry` | khóc | đau đớn tột cùng — **dùng 1 lần/phim** | sad |
| 11 | `angry` | giận | bị xúc phạm, bị cấm | neutral, determined |
| 12 | `determined` | quyết tâm | trước hành động ở phần 11 | fear, worry |
| 13 | `confused` | bối rối | luật của thế giới không khớp | curious, surprise |
| 14 | `suspicious` | nghi ngờ | nhìn một nhân vật/vật đáng ngờ | listen, confused |
| 15 | `disgust` | ghê tởm | bùn, mùi, thứ dơ | neutral, angry |
| 16 | `pain` | đau | va chạm, ngã | surprise |
| 17 | `tired` | mệt | sau hành động, trước cú ngoặt | sad, neutral |
| 18 | `relief` | nhẹ nhõm | ngay sau khi nguy hiểm qua | fear, worry |
| 19 | `hope` | hy vọng | phút cuối, trước khi giải quyết | relief, sad |
| 20 | `joy` | vui | đoạn kết | relief, hope |
| 21 | `proud` | tự hào | khi nhân vật làm được điều đúng | joy, determined |
| 22 | `smug` | đắc ý | kẻ bắt nạt, đối thủ | neutral, angry |
| 23 | `awe` | sửng sốt/choáng ngợp (miệng há) | lần đầu thấy điều kỳ diệu | surprise, fear |

**Ghi chú kỹ thuật:** mỗi nét mặt phải đổi **ít nhất ba thứ**: lông mày, mắt (mở/khép/hướng), và miệng.
Nếu chỉ đổi miệng, khán giả sẽ đọc ra là "mặt nạ". Nếu chỉ đổi lông mày, đọc ra là "mặt đơ".

---

## 4. Đầu và ánh nhìn — giới hạn bằng số

| Tham số | Giá trị | Vì sao |
|---|---|---|
| Xoay đầu (yaw) | **±70°** | quá 70–75° là bắt đầu thấy sau đầu |
| Xoay cổ + vai | đầu ≤ 55°, vai xoay thêm ≤ 20° | chia đều để không "vặn cổ" |
| Ngẩng/cúi (pitch) | ±25° | quá sẽ mất mắt dưới mí |
| Nghiêng đầu (roll) | ±12° | tạo cảm xúc mà không rối |
| Tốc độ quay đầu | 6–10 khung cho 60° | nhanh hơn = giật như robot |

Quy tắc bổ trợ: **muốn nhân vật nhìn về phía sau thì xoay cả thân**, đừng xoay cổ quá giới hạn.

---

## 5. Bốn lỗi diễn xuất đã trả giá, và cách chặn

| # | Lỗi | Nguyên nhân thật | Cách chặn |
|---|---|---|---|
| 1 | **Không có gì động đậy** | chỉ đặt nhân vật vào cảnh, không gán hành động | mỗi nhân vật trong mỗi cảnh **bắt buộc** có ≥ 1 mục `act` |
| 2 | **Quay đầu quá tay, thấy cả ót** | không clamp góc | clamp ±70° (mục 4); kiểm **khung cuối** của cú quay |
| 3 | **Tay vung ngược chiều** | nhầm trái/phải trong bộ xương | render 1 khung có cả hai tay cho mỗi cử chỉ mới; đối chiếu tên khớp |
| 4 | **Một phép gán sai làm đứng cả hàm nét mặt** | ghi vào thuộc tính không cho ghi → lỗi ném ra → phần còn lại của hàm không chạy | bọc **từng** phép ghi trong `pcall` và ghi log tên thuộc tính; giữ danh sách thuộc tính đã chứng minh ghi được |
| 5 | **Cử chỉ đúng nhưng sai thời điểm** | cử chỉ neo vào giây, không vào từ | mọi `act` neo vào `word`; kiểm 3 khung quanh từ đó |

---

## 6. Bảy khẩu hình tiếng Việt

Tiếng Việt có 12 nguyên âm nhưng chỉ cần **7 khẩu hình** cho lip-sync đọc được:

| Nhóm | Âm | Miệng | Tham số (khái niệm) |
|---|---|---|---|
| 1 | **a** | mở rộng, hàm dưới hạ nhiều | mở hàm cao, môi không tròn |
| 2 | **ă, â** | mở vừa, hơi căng | mở hàm vừa |
| 3 | **e, ê** | mở nhỏ, môi dẹt ngang | mở hàm thấp + kéo ngang |
| 4 | **i, y** | gần khép, dẹt mạnh | mở hàm rất thấp + kéo ngang mạnh |
| 5 | **o, ô, ơ** | mở vừa, môi tròn | tròn môi vừa |
| 6 | **u, ư** | mở nhỏ, tròn chặt | tròn môi mạnh + mở hàm thấp |
| 7 | **m, b, p** | hai môi khép | đóng môi |

- Phụ âm còn lại (t, n, ng, l, s, x, ch, tr, đ, k, h, ph, th, v, r, gi, qu) → **khẩu hình mở nhỏ mặc định**.
  Cố mô phỏng từng phụ âm sẽ làm miệng nhấp nháy giả tạo và nhanh hơn mức mắt người đọc được.
- Khi dừng giữa câu: về nhóm 2 hoặc khép nhẹ; **không mở to** khi không nói.
- Khi hết câu: đóng miệng trong 4–6 khung rồi mới chuyển nét mặt.

**Cách sinh khẩu hình từ dữ liệu (không cần nghe):**
```
với mỗi từ trong danh sách từ (có thời điểm bắt đầu/kết thúc):
    lấy chuỗi nguyên âm của từ (bỏ dấu thanh, giữ dấu mũ/móc)
    ánh xạ sang nhóm 1–7
    nội suy đều các khẩu hình trong khoảng thời gian của từ
```
Cách này cho kết quả khớp với phụ đề **tuyệt đối**, vì cả hai cùng sinh từ một nguồn.

---

## 7. Checklist diễn xuất (kiểm trên 5 cảnh liên tiếp)

- [ ] Không nhân vật nào đứng im hoàn toàn.
- [ ] Không nhân vật nào giữ một nét mặt suốt cảnh.
- [ ] Mỗi lần đổi nét mặt đều rơi đúng vào một từ có nghĩa.
- [ ] Không cú quay đầu nào vượt 70°.
- [ ] Tay trái/phải đúng chiều ở mọi cử chỉ.
- [ ] Người đang nghe có ít nhất một phản ứng (mắt, đầu, miệng).
- [ ] Ai cũng chớp mắt.
- [ ] Tư thế không đối xứng hoàn hảo.
- [ ] Không ai xuyên qua vật thể, không ai lơ lửng.
- [ ] Không ai lún đất (xem `06-so-loi.md` mục 1–2).


<!-- ==================== TỆP: references/05-am-thanh-phu-de.md ==================== -->

# ÂM THANH & PHỤ ĐỀ

---

## 1. Lời kể

| Chỉ số | Chuẩn | Cách đo |
|---|---|---|
| Nhịp đọc | 188 từ/phút (tiếng Anh) [KỂ]; **tiếng Việt: đo từ/phút trên WAV của bạn** | đếm từ ÷ thời lượng |
| Khoảng lặng trung vị | **≤ 0,36 s** [KỂ] | đếm khoảng lặng > 0,15 s |
| Khoảng lặng dài nhất | ≤ 1,0 s (trừ chỗ cố ý tạo khoảng thở) | như trên |
| Tổng thời gian lặng | ≤ 8% thời lượng | như trên |
| Đỉnh (peak) | không chạm trần số; không bị cắt (clipping) | kiểm biên độ |
| Nhiễu nền | không nghe thấy khi nghe bằng tai nghe | nghe |

**Nếu khoảng lặng quá dài** (lỗi thường gặp của giọng TTS): cắt **chỉ phần lặng**, giữ nguyên tốc độ nói,
rồi căn giờ lại toàn bộ. Không kéo giãn hay nén thời gian nói — nó làm giọng méo.

**Chọn giọng:** ưu tiên giọng tự nhiên (dịch vụ trả phí) nếu có; giọng miễn phí thường có giới hạn số ký tự
mỗi tuần và nhịp nghỉ dài hơn — nếu dùng, phải chạy bước cắt lặng ở trên. Dù dùng gì, **quyền sử dụng là của bạn**;
ghi rõ nguồn giọng trong báo cáo bàn giao.

**Không bao giờ tự đổi giọng của người dùng** sang giọng tổng hợp mà không hỏi. Nếu chỉ cần thử, nói rõ là bản thử.

---

## 2. Căn giờ: một nguồn sự thật

Mọi thứ phụ thuộc thời gian — phụ đề, khẩu hình, mốc cắt, thay đổi nét mặt, tiếng động — đều phải sinh từ
**một** danh sách từ kèm mốc thời gian (`words.json`) của **đúng file WAV đã duyệt**.

```
WAV đã duyệt  →  căn giờ  →  words.json  →  ┬→  phụ đề
                                            ├→  khẩu hình
                                            ├→  mốc cắt cảnh (cue_word)
                                            └→  neo tiếng động / nét mặt
```
Nếu WAV đổi (thu lại, cắt lặng, đổi giọng) → **căn giờ lại và dựng lại phụ đề**, không sửa tay từng dòng.

---

## 3. Phụ đề

| Luật | Chi tiết |
|---|---|
| Nguồn | từ `words.json`, **không** từ nhận dạng tự động |
| Độ dài dòng | ≤ 7 từ, chia theo cụm có nghĩa (không chia theo số ký tự) |
| Vị trí | đáy khung, trên vùng an toàn; **không bao giờ đè mặt** |
| Đồng bộ | lệch mỗi dòng ≤ 0,15 s so với tiếng |
| Chính tả | đúng dấu tiếng Việt, đúng tên riêng, không dòng mồ côi |
| Kiểu chữ | đậm, viền/tối nền để đọc được trên nền sáng; cỡ đủ đọc trên màn hình 6 inch |
| Từ nhấn | có thể in hoa **một** từ mỗi cảnh cho từ tượng thanh hoặc từ chốt; không lạm dụng |
| Câu hỏi tu từ | giữ nguyên dấu; không thêm dấu chấm than nếu kịch bản không có |

**Kiểm cuối:** đọc toàn bộ phụ đề một lượt, không xem hình. Nếu đọc thành một câu chuyện mạch lạc và đúng
chính tả thì đạt.

---

## 4. Nhạc

- Đặt **–7 dB dưới giọng**. Không có ngoại lệ "nhạc hay quá nên to hơn".
- Vào sau 2–4 giây đầu (để câu mở đầu trần, sạch).
- **Cắt nhạc** ở cú ngoặt và ở câu chốt — khoảng lặng đột ngột đắt hơn mọi tiếng riser.
- Lặp vòng hoặc cắt cho vừa độ dài; không fade dài ở cuối, cắt theo nhịp.
- Nếu người dùng đưa file nhạc từ video, tách audio trước rồi dùng; **quyền sử dụng là của người dùng** —
  nói rõ điều này khi giao.

---

## 5. Tiếng động — hai loại, đừng trộn

### 5.1. Tiếng "dấu câu" (nhịp dựng)
Bộ tối thiểu và cách dùng:

| Tiếng | Dùng ở đâu | Tần suất |
|---|---|---|
| **pop / click** | vật xuất hiện, chữ hiện, một ý mới | nhiều, nhẹ |
| **whoosh** | chuyển cảnh nhanh, lia máy, cắt cảnh | mỗi cú cắt lớn |
| **riser** | trước một phát hiện; kết thúc **đúng** lúc lộ ra (độ dài riser = khoảng dẫn) | 2–4 lần/phim |
| **riser sợ** | trước tai hoạ | 1 lần |
| **transition** | đổi địa điểm hoặc đổi thời gian | mỗi lần đổi |
| **shutter** | ảnh chụp, khoảnh khắc đóng băng | khi có |
| **clock tick** | chờ đợi, căng thẳng | thưa |
| **money / kim loại** | tiền, vàng, kim loại | khi có |
| **loading** | khoảng chờ có chủ đích | hiếm |

Nguyên tắc: tiếng dấu câu **đánh dấu một sự kiện trong hình**, không rải đều theo nhịp đều đặn.

### 5.2. Tiếng của thế giới truyện
Đặt theo **quy tắc vật thể trên hình**, không đặt tay từng cảnh:

| Trên hình có | Thì có tiếng |
|---|---|
| mưa / tuyết rơi | nền mưa (lặp), lộp bộp |
| lửa, nến, đuốc | nền lửa, lách tách |
| sấm chớp | sấm sau chớp 0,3–0,8 s |
| đám đông | nền nói chuyện, xa gần |
| bước chân | tiếng bước, khớp tốc độ đi |
| cửa | cót két, đóng sầm |
| nước | nhỏ giọt, chảy, bắn |
| vật xuất hiện | tiếng của vật đó, đúng lúc nó hiện |

Nếu thiếu tiếng cho một vật quan trọng: ghi vào danh sách cần bổ sung, **xin phép trước khi tải**, và kiểm tên
file sau khi tải (đừng đoán nội dung âm thanh mà không nghe — nếu không nghe được thì nhờ người dùng xác nhận).

### 5.3. Mật độ
- Cảnh > 1,5 s: **≥ 1 lớp tiếng** (nền hoặc dấu câu).
- Cảnh có va chạm: thêm **1 tiếng điểm** đúng khung va chạm.
- Không có cảnh nào im hoàn toàn, trừ khi im là ý đồ (trước câu chốt) — và khi đó nên im **có chủ đích 1–2 giây**.

---

## 6. Trộn

| Lớp | Mức |
|---|---|
| Giọng | 0 dB (chuẩn) |
| Nhạc | –7 dB |
| Tiếng thế giới (nền) | –14 đến –20 dB |
| Tiếng dấu câu | –6 đến –10 dB (điểm), không lấn giọng |
| Giới hạn cuối | không vượt trần; nén nhẹ nếu đỉnh vượt |

**Bạn không nghe được mix.** Vì vậy: ghi rõ từng lớp ở đâu, và **nhờ người dùng nghe**. Không khẳng định
"mix đã cân" khi chưa có ai nghe.

---

## 7. Kiểm cuối về âm thanh

- [ ] Nghe trên **loa điện thoại** (điều kiện thật của khán giả).
- [ ] Giọng không bị nhạc lấn ở bất kỳ đoạn nào.
- [ ] Không có khoảng lặng chết > 1 s ngoài chỗ cố ý.
- [ ] Mọi va chạm lớn đều có tiếng điểm.
- [ ] Tiếng nền không bị cắt cụt ở mốc cảnh.
- [ ] Phụ đề và tiếng khớp (kiểm 5 dòng ngẫu nhiên).
- [ ] Tiếng kết thúc sau hình (hoặc cùng lúc), không cắt trước khi hình hết.


<!-- ==================== TỆP: references/06-so-loi.md ==================== -->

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


<!-- ==================== TỆP: references/07-qa-do-luong.md ==================== -->

# QA & ĐO LƯỜNG — cây thước và cách chấm trung thực

> Nguyên tắc gốc: **đừng chỉ đo video mẫu. Đo video của mình bằng đúng cách đó. Chỗ nào khác nhau, đó là
> danh sách việc cần sửa.** Đây là kỹ năng quan trọng nhất trong toàn bộ tài liệu này.

---

## 1. Đo cái gì (bộ tối thiểu)

| # | Chỉ số | Cách tính | Ngưỡng |
|---|---|---|---|
| 1 | Độ dài cảnh | phát hiện cắt bằng khác biệt khung; đếm khung giữa hai cắt | TB 1,4–1,6 s · p95 < 4 s |
| 2 | % cảnh có máy quay chuyển động | với mỗi cảnh, đo chuyển động nền (không tính chủ thể) giữa khung đầu và khung cuối | ≥ 90% (mục tiêu 93–96%) |
| 3 | Mức "sống" của khung | trung bình khác biệt giữa 2 khung liền nhau | so với bản mẫu (bản mẫu ~9–10 theo thang riêng) |
| 4 | Khung lặp | đếm bộ 3 khung liên tiếp giống nhau | **0** |
| 5 | Khung màu lạ / vật đánh dấu | đếm pixel trong dải magenta, hoặc màu không có trong bảng màu cảnh | **0** |
| 6 | Vị trí mắt | phát hiện vùng mặt/da, tính % chiều cao khung từ mép trên | 38–43% |
| 7 | Góc nghiêng | góc của đường chân trời/đường thẳng đứng trong khung | khớp `roll` trong shot card, lệch ≤ 0,5° |
| 8 | Mật độ chi tiết | tỷ lệ pixel cạnh (Sobel nhẹ) | so với bản mẫu; thường ≥ 13% |
| 9 | Nhịp đọc | từ/phút từ WAV; khoảng lặng trung vị, dài nhất | từ/phút ≈ chuẩn của bạn; lặng trung vị ≤ 0,36 s |
| 10 | Cung sáng–tối | độ sáng/độ ấm trung bình theo 3 đoạn phim | ấm dần có kiểm soát; không tăng quá ~1,7 lần giữa đầu và cuối |
| 11 | Vị trí phụ đề | % chiều cao của đường đáy phụ đề | ~71% (không đè mặt) |
| 12 | Đồng bộ | lệch giữa mốc cảnh/phụ đề và từ tương ứng | ≤ 0,15 s |

**Bản mẫu phải được đo bằng đúng bộ này.** Không có hồ sơ bản mẫu thì mọi so sánh chỉ là cảm tính — hãy nói rõ
điều đó trong báo cáo.

---

## 2. Thang điểm nhìn (10 mục, mỗi mục 0–10)

Chấm bằng mắt, trên **bảng khung hình** (mỗi cảnh một khung), đặt cạnh bảng khung của bản mẫu.

| # | Mục | Câu hỏi | 10 điểm trông thế nào |
|---|---|---|---|
| 1 | Tạo hình nhân vật | khối rõ, màu phẳng, mặt vẽ, siloet đọc được? | mỗi nhân vật nhận ra ngay từ khung nhỏ |
| 2 | Thế giới | bề mặt có kết cấu, có sương, có chiều sâu? | nền có ba lớp rõ (tiền cảnh, chủ thể, hậu cảnh) |
| 3 | Cỡ cảnh | tỷ lệ trung/cận/rộng giống bản mẫu? | không có cảnh nào "lửng lơ" |
| 4 | Góc & độ cao máy | ngang mắt người; cao cho bản đồ/đám đông; thấp chỉ cho mối đe doạ? | góc nào cũng có lý do |
| 5 | Chuyển động máy | push-in đều; giật chỉ ở câu chốt; rung chỉ ở va chạm? | cảm giác "máy đang sống" |
| 6 | Dàn cảnh | khung đầy (người, vật, nền) mà chủ thể vẫn rõ? | không có khung trống |
| 7 | Ánh sáng & màu | đúng cảm xúc từng đoạn; mặt luôn đọc được? | đêm vẫn thấy mắt |
| 8 | Hiệu ứng | mưa/lửa/tuyết đọc đúng, không bùng trắng? | hiệu ứng phục vụ hình, không phải pháo hoa |
| 9 | Nét mặt & phụ đề | nét mặt đổi theo lời; phụ đề không đè mặt? | đọc được cảm xúc mà không cần nghe |
| 10 | Tổng thể | có ra cùng một series với bản mẫu? | không cần nói cũng nhận ra cùng "nhà sản xuất" |

**Điểm nhìn = tổng 10 mục (0–100).**

---

## 3. Cách tính điểm cuối, và cách không tự lừa mình

```
Điểm cuối = 0,7 × điểm đo (từ bộ 12 chỉ số, chuẩn hoá 0–100)
          + 0,3 × điểm nhìn (thang 10 mục)
```
- **Mục tiêu của dự án là 85.** Khi đạt, hãy nói rõ để người dùng quyết định có tắt vòng tự cải thiện hay không.
- **Điểm đo cao + điểm nhìn thấp = đang bị "game" con số.** Tin bảng khung hình, không tin điểm.
- **Hai người chấm (hoặc hai lần chấm) lệch nhau ±4 điểm** trên cùng bộ ảnh. Đừng đọc chênh lệch 2 điểm
  như một sự thật; hãy so từng mục.
- Nhịp đọc và khoảng lặng chiếm ~10 điểm và **phụ thuộc bản thu của người dùng**, không phụ thuộc người dựng — nói rõ.

---

## 4. Quy trình QA ba lớp

### Lớp 1 — trước khi duyệt bảng phân cảnh
- Chấm điểm nhìn trên bảng khung (mỗi cảnh 1 khung) + điểm đo màu/chi tiết.
- So từng cảnh với bản mẫu: cỡ cảnh, độ đầy của khung, hướng sáng.
- Kiểm riêng các cảnh có **chuyển động**: render thêm khung ở ~15% và ~85% của cảnh đó và xem cả hai.
  Một khung duy nhất không thể chứng minh chuyển động đúng.

### Lớp 2 — trước khi giao bản cắt
- Chạy bộ đo (mục 1) trên file thật.
- Chạy checklist đặc tả (`01-dac-ta-yeu-cau.md`).
- Quét toàn phim: khung lặp, khung màu lạ, giao diện, vật quay lưng.

### Lớp 3 — "mắt mới"
- Nếu có thể, nhờ một người/agent **không biết mình mong đợi gì** chấm 10 mục trên bảng khung hình,
  kèm một câu bằng chứng cho mỗi mục và ba thay đổi đưa video gần bản mẫu nhất.
- Nếu không có, tự chấm nhưng **nói rõ là tự chấm**.

---

## 5. Mẫu báo cáo QA (dán vào báo cáo bàn giao)

```md
# QA — <tên dự án> — <ngày>

## Số đo
| Chỉ số | Bản mẫu | Bản này | Đạt? |
|---|---|---|---|
| Cảnh TB |  |  |  |
| p95 độ dài cảnh |  |  |  |
| % cảnh động |  |  |  |
| Khung lặp |  |  |  |
| Khung màu lạ |  |  |  |
| Vị trí mắt |  |  |  |
| Lệch góc nghiêng |  |  |  |
| Mật độ chi tiết |  |  |  |
| Từ/phút |  |  |  |
| Lặng trung vị |  |  |  |

## Điểm nhìn (0–10 mỗi mục)
1 tạo hình __ · 2 thế giới __ · 3 cỡ cảnh __ · 4 góc máy __ · 5 chuyển động __
6 dàn cảnh __ · 7 ánh sáng __ · 8 hiệu ứng __ · 9 mặt & phụ đề __ · 10 tổng thể __
→ tổng __/100 (người chấm: tự chấm / mắt mới)

## Điểm cuối
0,7 × ___ + 0,3 × ___ = ___

## Ba thay đổi đưa video gần bản mẫu nhất
1.
2.
3.

## Chưa kiểm
-
```

---

## 6. Vòng tự cải thiện (sau mỗi video)

1. Ghi báo cáo QA vào thư mục dự án.
2. Cập nhật `06-so-loi.md`: thêm lỗi mới **kèm cách phát hiện**; chuyển lỗi đã xử lý ở gốc xuống mục cuối.
3. Nếu một bài học là **mặc định sai** (ánh sáng, cỡ cảnh, cỡ chữ phụ đề, tốc độ đi): sửa ở gốc, render lại
   đúng một khung để xác nhận nó đẹp hơn, rồi ghi "đã đưa vào gốc".
4. Tối đa **5 bài học mới** mỗi video. Nhiều hơn thì không ai nhớ, và vòng cải thiện thành nghĩa trang.
5. Nói với người dùng: điểm, so với video trước, và ba thay đổi lớn nhất.


<!-- ==================== TỆP: references/08-boi-canh-tai-nguyen.md ==================== -->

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


<!-- ==================== TỆP: references/09-ban-giao.md ==================== -->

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


<!-- ==================== TỆP: templates/du-an-digest.md ==================== -->

# DIGEST DỰ ÁN — <tên dự án>

> Sao chép tệp này vào thư mục dự án, điền, và dán nội dung vào đầu cuộc trò chuyện mới.
> Quy tắc: mỗi dòng có thông tin **kiểm được**; không có chỗ cho "chắc là".
> Cập nhật lần cuối: <ngày>

---

## 0. Một dòng tóm tắt
<Ví dụ: Phim 2 phút, ngôi thứ nhất, tiếng Việt, thế giới "trời tối người ta mới đi làm". Đang ở bước 5/9, đã duyệt shot card 1–14, chờ quay 15–22.>

## 1. Thông số
| Mục | Giá trị |
|---|---|
| Phong cách | hoạt hình khối kiểu Roblox, dọc 9:16 |
| Thời lượng mục tiêu | ___ giây |
| Ngôn ngữ / ngôi kể | tiếng Việt / ngôi thứ nhất |
| Mức độ đáng sợ | nhẹ / vừa / mạnh (mặc định: vừa, không máu me) |
| Đầu ra | 9:16, ___ × ___ px, 30 fps |
| Công cụ dựng | (ví dụ: Roblox Studio qua AI · hoặc engine code · hoặc khác) |
| Người duyệt | <tên> |

## 2. Trạng thái quy trình
| Bước | Trạng thái | Người duyệt | Ngày |
|---|---|---|---|
| 1 Tiêu đề | ✅ / ⬜ |  |  |
| 2 Kịch bản |  |  |  |
| 3 Giọng đọc |  |  |  |
| 4 Chia cảnh |  |  |  |
| 5 Shot card |  |  |  |
| 6 Bối cảnh & nhân vật |  |  |  |
| 7 Quay |  |  |  |
| 8 Ghép / phụ đề / âm thanh |  |  |  |
| 9 QA |  |  |  |

## 3. Kịch bản
- Đường dẫn: `______`
- Số từ: ___ · số câu: ___ · câu trung vị: ___ từ · câu dài nhất: ___ từ
- Từ/phút đo trên WAV của tôi: ___ (⇒ 2 phút ≈ ___ từ)
- Cú ngoặt ở ___% · Câu cuối (___ từ): "______"
- Chi tiết đã gieo → đã gặt: (liệt kê 3 cặp)

## 4. Giọng đọc
- WAV: `______` · thời lượng ___ s · nguồn giọng: ______
- Danh sách từ: `______` (đã căn giờ: có/không)
- Lặng trung vị ___ s · lặng dài nhất ___ s
- Ghi chú: (nhiễu, clipping, chỗ cần thu lại)

## 5. Nhân vật
| Tên | Vai | Cao (đv) | Màu chủ đạo | Loại đầu | Ghi chú |
|---|---|---|---|---|---|
|  |  |  |  |  |  |

## 6. Bối cảnh
| # | Tên | Trạng thái | Ghi chú |
|---|---|---|---|
| 1 |  | đã dựng / đã kiểm / thiếu |  |

## 7. Shot card
- Đường dẫn: `______`
- Số cảnh: ___ · đã duyệt: ___ · đã quay: ___
- Cảnh đang lỗi: (số hiệu + triệu chứng)

## 8. Lỗi đang mở (trích từ sổ lỗi)
| Số hiệu | Triệu chứng | Đang xử lý thế nào |
|---|---|---|
|  |  |  |

## 9. Việc tiếp theo (đúng MỘT việc)
> ______________________________________________________

## 10. Không được làm trong phiên này
- Không dựng lại: ______
- Không đổi: ______ (ví dụ: giọng đọc đã duyệt, kịch bản đã duyệt)
- Không tải / cài / ghi tệp / đổi quyền khi chưa hỏi.

## 11. Giới hạn đang có
- Dung lượng trống: ______
- Thời gian: ______
- Quyền / công cụ: ______

## 12. Nhật ký phiên (3 dòng gần nhất)
| Ngày | Đã làm | Đã duyệt | Còn mở |
|---|---|---|---|
|  |  |  |  |

---

### Ghi chú cho AI đọc tệp này
1. Đừng giả định bạn biết phiên trước. Tệp này là nguồn sự thật duy nhất.
2. Nếu hiện trạng khác tệp này: **hỏi**, và ưu tiên thông tin mới từ người dùng.
3. Hỏi tối đa **3 câu** (mục 4 của `09-ban-giao.md`), rồi làm đúng một việc ở mục 9.
4. Nói rõ phần nào bạn **chưa** kiểm được.


<!-- ==================== TỆP: templates/shot-card.csv ==================== -->

id,cue_word,dur,set,subject,shot,cam_pos,cam_target,fov,roll,move,move_from,move_to,act,face_at,sfx,sub,fix,check
01a,0,1.6,hallway,actor,WIDE,"0,6.2,-16","0,2.46,0",70,-9,dolly,16.0,13.6,,40,,"Tôi nghe thấy tiếng cửa mở sau lưng.","ẩn vật đánh dấu","nhân vật ~23% khung, không cắt đầu"
01b,3,1.5,hallway,actor,MED,"-2.4,4.9,-7.6","0,3.64,0",70,7,dolly,7.6,5.93,"gaze:cua@5",40,,"tiếng cửa mở sau lưng","clamp đầu ±70","khung cuối vẫn thấy trọn đầu"
01c,5,1.4,hallway,actor,MED,"2.2,4.8,6.9","0,3.72,0",70,-6,dolly,7.0,5.6,"face:so@5;hand:nam_cua@5",40,,"…sau lưng.","kiểm tay trái/phải","tay nắm đúng cạnh cửa"
01d,7,0.8,hallway,door_handle,DETAIL,"1.1,3.3,10.6","0,3.2,9.2",70,12,dolly,1.7,1.56,,40,,,,"hướng mặt trước của cửa","tay nắm ~45% khung"
01e,8,1.2,hallway,actor,CU,"0,4.85,-4.2","0,4.11,0",70,-5,dolly,4.2,3.86,"face:hoang_mang@8;lip:auto",40,,"Nhưng trong căn nhà này…","độ sáng mặt","mắt ở 40%, chừa 8% trên đầu"


<!-- ==================== TỆP: CHANGELOG.md ==================== -->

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

