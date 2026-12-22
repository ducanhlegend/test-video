# SỔ TAY CHUYÊN GIA — PHIM KỂ CHUYỆN BẰNG ROBLOX STUDIO
### Bản đồ nghề để dựng video hoạt hình khối kiểu Roblox, 9:16, ngôi thứ nhất, tiếng Việt
Phiên bản 1.0 · 22/12/2026 · Người lập: trợ lý trong workspace `test-video`

---

## 0. ĐỌC TRƯỚC: nguồn, mức tin cậy, và cách đọc tài liệu này

Tôi đã đọc: (1) transcript video hướng dẫn của kênh "Mình là Minh", (2) hồ sơ bàn giao dự án Roblox trong Drive,
(3) `huong_dan_video_hoat_hinh_ke_chuyen.txt`, (4) bộ skill `blocky-3d-story-video` (SKILL.md, lessons.md,
qa-and-learning.md, story-format.md, title-script-style.md), (5) file WAV `In_this_world_…wav` (125,01 giây,
41 khoảng lặng > 0,15 s, lặng trung vị 0,15 s, dài nhất 0,5 s, tổng lặng 6,9 s — nhịp đọc rất khít, không có
khoảng lặng chết).

Mọi con số dưới đây được gắn nhãn:

| Nhãn | Nghĩa |
|---|---|
| **[KỂ]** | Số liệu do tác giả video nói. Chưa kiểm chứng trên máy bạn. Dùng làm giả thuyết, không làm luật. |
| **[ĐO]** | Số tôi đo được ngay trong phiên này, hoặc đo bằng script trong studio của bạn. |
| **[STUDIO]** | Bài học đã trả giá trong `lab/lessons.md` của chính dự án bạn. Đây là loại đáng tin nhất. |
| **[SUY LUẬN]** | Kết luận kỹ thuật của tôi từ ba loại trên. Có thể sai — tôi sẽ nói rõ khi cần bạn xác nhận. |

Điều quan trọng nhất cần nói ngay: **transcript kia không phải một câu chuyện thành công về prompt.** Nó là nhật ký
của một vòng đo–sửa–đo. Tác giả tự bác bỏ lời hứa trong thumbnail của mình ("Mình đã nói dối bạn trong thumbnail").
Con số thật: **hơn 2.000 lượt Claude trả lời, hơn 2 triệu token viết ra, gần 900 triệu token đọc vào, gần 24 giờ**,
và **50 chỗ phải sửa trong skill** riêng ở bài thử thứ hai **[KỂ]**. Bất kỳ ai hứa "một prompt ra video" đều đang
bán cho bạn đúng cái vòng lặp đó, chỉ là giấu đi.

---

## 1. BA ĐIỀU ĐÁNG HỌC NHẤT (phần còn lại của tài liệu chỉ là chi tiết của ba điều này)

### 1.1. Thứ có giá trị không phải video, mà là *thước đo*
Tác giả tách 5 video tham chiếu thành **37.000 khung hình, 718 cảnh**, đo từng cảnh: độ dài cảnh, máy quay có
chuyển động hay không, cỡ cảnh, vị trí mắt, góc nghiêng **[KỂ]**. Rồi làm đúng việc mà 99% người làm bỏ qua:
**đo lại chính video của mình bằng cùng cây thước đó, và lấy hiệu số làm danh sách việc cần sửa.**
Đây là mẹo duy nhất trong video mà tác giả gọi là "quan trọng nhất", và đúng là vậy.

Hệ quả cho bạn: **đừng bắt đầu bằng việc dựng cảnh. Bắt đầu bằng việc dựng thước đo.** Một khi có thước, mỗi
vòng lặp có đích rõ ràng, và Claude thôi đoán mò — đây cũng là lý do duy nhất khiến 17 giờ rút xuống 1,5 giờ.

### 1.2. 80% thời gian đầu tiên bị ăn bởi *hạ tầng*, không phải *sáng tạo*
Danh sách lỗi trong transcript gần như toàn là hạ tầng: mã phiên Studio đổi, quyền tải asset, khung hình lặp,
màn hình tắt, marker lọt vào video, tỷ lệ khung hình. Không có lỗi nào là "kể chuyện dở".
→ Việc của bạn và tôi: **đóng băng hạ tầng thành quy trình cố định** (mục 3 và mục 7). Sau đó mới nói tới nghệ thuật.

### 1.3. Mỗi chủ đề mới lại đẻ ra lỗi mới — nên ngân sách phải tính trước
Bài thử 1 (chép lại 30 giây của người khác): 24 phút, 163 lượt. Bài thử 2 (chủ đề mới hoàn toàn): video 1,5 giờ
**nhưng sửa skill thêm 2,5 giờ, 50 chỗ** **[KỂ]**. Nghĩa là: *năng lực tái sử dụng* chỉ giải phóng bạn khỏi lỗi cũ,
không miễn cho bạn lỗi mới. Kế hoạch thực tế: **1 giờ dựng + 1,5–2,5 giờ sửa cho mỗi chủ đề lạ**, giảm dần khi
sổ lỗi (mục 6) dày lên.

---

## 2. PHÂN VAI: ai làm gì trong dây chuyền này

Đây là chỗ nhiều người hiểu sai và mất hàng chục giờ. Ba thực thể, ba khả năng khác nhau:

| Thực thể | Làm được | Không làm được |
|---|---|---|
| **Bạn** | Viết/duyệt kịch bản, thu WAV giọng đọc, bấm các nút quyền trong Studio, nghe mix, duyệt bản cắt | Bay tay 200 lần; nhớ 718 cảnh |
| **Claude Desktop (MCP `Roblox_Studio`)** | Liệt kê phiên, đặt object, chạy Luau, chụp màn hình, quay video **trong Studio** | Tự bật quyền Studio, tự cài phần mềm, tự tải asset lên Roblox, "nghe" hay "xem" video thành phẩm |
| **Tôi (trợ lý ở đây)** | Viết kịch bản + kiểm bằng số, dựng bảng phân cảnh thành *dữ liệu* (shot card), tính toán máy quay, viết script đo/QA, giữ sổ lỗi, đọc khung hình bạn gửi lên | **Không kết nối Studio của bạn**, không tự tải/cài/ghi file lên máy bạn, không tự upload lên Roblox |

Ba hệ quả vận hành, ghi vào hợp đồng miệng giữa chúng ta:

1. **Tôi không bao giờ nói "đã xem" một khung hình tôi chưa thấy.** Nếu cần kiểm tra hình, bạn (hoặc Claude Desktop)
   phải chụp/gửi, hoặc tôi yêu cầu đúng một lần chụp có mục đích. Hồ sơ bàn giao của bạn đã ghi rõ: bạn không thích
   chụp màn hình liên tục và lo dung lượng ổ đĩa — tôi tôn trọng điều đó: **chụp có mục đích, có câu hỏi, có số lượng**.
2. **Tôi giao dữ liệu, không giao "cảm hứng".** Mỗi cảnh tôi đưa ra dưới dạng một dòng shot card có toạ độ, FOV,
   roll, quỹ đạo máy — để Claude Desktop chỉ việc thi hành, không phải suy luận. Đây là đòn bẩy giảm token lớn nhất.
3. **Máy bạn gần đầy ổ đĩa** (theo hồ sơ). Vì vậy mọi thứ sinh ra phải nhẹ: không kết xuất 4K, không lưu 37.000 khung,
   không tải model nặng khi chưa hỏi.

---

## 3. TẦNG ROBLOX STUDIO — quy trình sống còn (đây là phần transcript nói rõ nhất)

### 3.1. Kết nối
1. Cài **Roblox Studio** (bản Windows), đăng nhập.
2. Bật cổng MCP của Studio cho AI (Studio có sẵn server MCP cục bộ; gõ một dòng lệnh cấu hình là Claude Desktop
   thấy khoảng **39 công cụ**: đặt object, chạy Luau, chụp hình, quay video) **[KỂ]**.
3. Trong Claude Desktop: thêm MCP server cục bộ, khởi động lại app, kiểm tra danh sách tool.

> Tên chính xác của server, câu lệnh cấu hình và số tool **phụ thuộc phiên bản Studio đang cài**. Đừng tin transcript
> ở mức từng chữ. Việc đầu tiên khi mở máy: **đếm tool và đọc mô tả từng tool**, ghi vào mục 3.7 của tài liệu này.

### 3.2. Luật số 1: KHÔNG BAO GIỜ dùng lại mã phiên cũ
Mỗi lần mở lại một cảnh, Studio đổi mã số phiên. Claude gọi mã cũ → **không có gì xảy ra, không có lỗi** (kiểu thất bại
tệ nhất vì im lặng) **[KỂ]**, và hồ sơ bàn giao của bạn cũng dặn đúng điều này.
**Quy trình cố định, mỗi lượt, không ngoại lệ:**

```
1) list_sessions  → in ra: tên place, đường dẫn file, thời điểm mở
2) chọn phiên khớp đúng tên place + đúng thư mục; in lại lựa chọn cho người dùng xác nhận
3) ping/health-check phiên đó (một lệnh đọc vô hại, ví dụ in workspace.Name)
4) chỉ sau đó mới ghi
```

### 3.3. Luật số 2: quyền là của con người
- Muốn đưa asset vào tài khoản/phòng, phải **bật quyền trong Settings của Studio**. Claude không tự bật được
  → cả buổi phải chờ bạn bấm **[KỂ]**. Vì thế: **làm một lần, làm đủ**, theo checklist dưới, trước khi bắt đầu phiên dài.

**Checklist quyền — bấm một lần cho cả dự án:**
- [ ] Studio → Settings: bật các quyền liên quan plugin/asset mà dự án cần (đọc tên quyền thực tế trên máy bạn rồi ghi lại).
- [ ] Game Settings → Security → **Allow HTTP Requests** (nếu pipeline cần gọi HTTP).
- [ ] Studio → Settings → **"chia sẻ dữ liệu sử dụng với Roblox"** — mặc định **BẬT**; đây là chỗ ít ai để ý, bạn nên tự xem
      và quyết định trước khi làm **[KỂ]**.
- [ ] Tắt sleep/screen saver của Windows cho phiên quay dài (`powercfg` hoặc Settings → Power).
- [ ] Tắt "Reduce animations / transparency effects" của Windows nếu thấy Studio tụt fps lúc quay.

### 3.4. Luật số 3: tải asset là đường gãy nhiều nhất — dùng chuỗi dự phòng
Triệu chứng **[KỂ]**: lệnh tải đồ của Studio báo **không có quyền, kể cả với đồ miễn phí**.
Chuỗi xử lý (thử theo thứ tự, dừng ở cái đầu tiên chạy):

| Bước | Cách | Ghi chú |
|---|---|---|
| A | `InsertService:LoadAsset(id)` | Chỉ chạy khi asset thuộc chủ place hoặc được phép; hay gặp "không có quyền" |
| B | Chèn qua Toolbox **một lần bằng tay**, rồi trong Luau **clone** từ bản đã chèn | Bền nhất cho bộ tài nguyên dùng lại nhiều lần |
| C | Ngữ cảnh plugin: `game:GetObjects("rbxassetid://<id>")` rồi `Parent` | Cần chạy trong plugin/Studio context |
| D | Tự dựng bằng khối (Part/Union) | Chậm nhưng **kiểm soát 100%**, và không bao giờ bị từ chối quyền |

**Sau khi tải, luôn làm 5 việc này** (bỏ qua là lỗi hiện ra lúc quay):
1. **Gỡ sạch script** trong model: duyệt `GetDescendants()`, `Destroy()` mọi `Script`/`LocalScript`/`ModuleScript`.
2. **Neo (Anchor) toàn bộ BasePart** — đồ tải về thường rơi **[KỂ: "nhà tự rơi ra từng mảnh"]**.
3. **Chuẩn hoá hướng mặt trước**: mọi model quy ước mặt trước nhìn về **-Z**; xác nhận trước khi quay
   (bài học "bồn cầu vàng quay lưng" **[KỂ]** — model không có khái niệm trước/sau nên Claude đặt ngược).
4. **Đo kích thước thật** (`model:GetBoundingBox()` hoặc `GetExtentsSize()`) và ghi vào sổ tài nguyên.
5. **Đặt vào một Folder có tên** (`Assets/Set/…`) để lần sau clone, không tải lại.

### 3.5. Luật số 4: quay dọc 9:16 — đừng quay màn hình ngang
Màn hình ngang thì quay màn hình không ra video dọc nét **[KỂ]**. Cách đúng: **điện thoại ảo ngay trong Studio**.

**[SUY LUẬN] Ba cách, xếp theo độ tin cậy:**

| Cách | Làm gì | Ưu / Nhược |
|---|---|---|
| **1. Device Emulator (khuyến nghị)** | Tab Test → Device Emulator → chọn máy dọc (kiểu iPhone) → viewport bị ép đúng khổ dọc, quay bằng công cụ quay của Studio | Đúng tỷ lệ *từ gốc*, FOV dọc áp đúng, không phải crop. Nhược: độ phân giải bị giới hạn theo thiết bị ảo → cần kiểm tra pixel thật trước khi quay cả phim |
| 2. Cửa sổ Studio dọc | Kéo cửa sổ Studio thành hình cao–hẹp, viewport theo cửa sổ | Nhanh, nhưng dễ rung khi thao tác và khó tái lập chính xác |
| 3. Mặt nạ letterbox | ScreenGui hai thanh đen trái/phải, chỉ để lộ dải 9:16 ở giữa | Chỉ nên dùng để *kiểm tra bố cục*; nếu dùng để quay thì mất ~68% chiều ngang khung hình (xem dưới) |

Vì sao cách 3 tệ: từ khung 16:9, để còn 9:16 mà giữ nguyên chiều cao thì phải bỏ
`1 − (9/16)/(16/9) = 1 − 81/256 ≈ 68%` chiều ngang. Đó là cắt cụt, không phải "quay dọc".

**Hệ quả quang học quan trọng [SUY LUẬN]:** `Camera.FieldOfView` của Roblox là **FOV dọc**. Với khung 9:16,
FOV ngang nhỏ hơn nhiều: `θh = 2·atan(tan(θv/2)·9/16)`. Ví dụ θv = 70° → θh ≈ 43,5°. Nghĩa là khung dọc
**hẹp theo chiều ngang**: hai nhân vật đứng cạnh nhau rất dễ bị cắt vai, và chuyển động lia ngang "trông nhanh"
hơn thực tế. Đây là lý do kỹ thuật khiến bản gốc dùng **cảnh trung** và **góc chéo**, chứ không phải hai-shot ngang.

### 3.6. Luật số 5: đo tốc độ khung hình trước khi quay, mỗi lần
Triệu chứng **[KỂ]**: cứ ba khung thì hai khung lặp. Nguyên nhân: **cửa sổ Chrome nằm đè lên Studio**, Windows coi
Studio bị che nên **hạ ưu tiên vẽ**. Cách sửa: trước mỗi lần quay, đưa Studio lên trên cùng và **đo FPS**;
**dưới 58 fps thì quay lại**.

**Quy trình 5 bước trước mỗi cảnh quay:**
```
1) Đóng/thu nhỏ Chrome. Studio ở foreground, không bị che (kể cả bởi thanh taskbar trong suốt).
2) Nhích chuột một chút cho màn hình thức (lần đi ra ngoài, màn hình tắt → Studio ngừng vẽ → lần quay treo) [KỂ]
3) Đo FPS trong 2 giây: đếm Heartbeat/RenderStepped; yêu cầu ≥ 58 fps.
4) Đo lại sau khi đặt camera thật (camera xa + nhiều part = tụt fps).
5) Quay. Xong: kiểm 3 khung liên tiếp xem có trùng nhau không (script mục 7).
```

### 3.7. Nhật ký phiên (điền vào mỗi lần mở máy)
| Ngày | Place / file | Mã phiên | Số tool MCP thấy | Quyền đã bật | FPS đo được | Ghi chú |
|---|---|---|---|---|---|---|
|  |  |  |  |  |  |  |

---

## 4. NGỮ PHÁP HÌNH ẢNH — bộ số đo được, và cách dùng trong Roblox

### 4.1. Bảng chuẩn
| Thông số | Bản gốc **[KỂ]** | Quy đổi sang Roblox **[SUY LUẬN]** | Ghi chú thực chiến |
|---|---|---|---|
| Cảnh có máy quay di chuyển | **93–96%** | Gần như mọi shot có dolly/lia, không zoom | Đừng "đứng yên cho chắc" — đo trên bản của bạn đã cho thấy cảnh tĩnh là lỗi nặng nhất |
| Độ dài cảnh trung bình | **~1,5 s** | ~45 khung @30fps | Một cảnh = một câu hoặc một mệnh đề |
| Cảnh dài nhất | **gần như không quá 4 s** | ≤ 120 khung | Quá 4 s phải có lý do kể chuyện |
| Đường cong tốc độ | **đều, rồi cắt** — không chậm–nhanh–chậm | **Tween Linear**, không `EasingStyle` mềm | Đây là chỗ ngược với mọi tutorial "cinematic" trên mạng |
| Ống kính | **gần bằng mặc định Studio**, không góc hẹp kiểu phim | **FOV 65–75** (mặc định 70) | Góc hẹp (FOV < 40) làm mất chất "đồ chơi" |
| Mắt nhân vật | **~40% từ mép trên** | đặt camera cao ngang mắt, chừa 40% phía trên | Chừa chỗ cho phụ đề + tai thỏ |
| Cảnh trung | **~40%** tổng số cảnh | | Xương sống của phim |
| Cảnh cận | **~2%** (kênh tham chiếu) | dùng cho đúng câu chốt | Đừng lạm dụng; cận cảnh trong khung dọc rất dễ cắt trán |
| Góc chéo (Dutch) | **nhiều cảnh nhìn chéo**, lệch TB **11°** | `roll ∈ [−15°, −5°] ∪ [5°, 15°]` | Sau khi sửa: lệch còn **0,3°** — nghĩa là phải **đặt roll bằng số**, không "ước lượng bằng mắt" |
| Câu chốt | **giật vào thật nhanh**, không đẩy từ từ | push 25–40% trong **4–6 khung**, Linear | Ví dụ "tấm bảng giá hai xu" |
| Số bối cảnh | ≥ 6 địa điểm cho 2 phút **[STUDIO]** | | Một con phố + một căn bếp là quá ít |

### 4.2. Công thức máy quay (dùng cho shot card, không cần Claude suy luận)
Với nhân vật Roblox cao **5,2 studs** (mắt ~4,6–4,8), FOV dọc θv:

```
Chiều cao khung nhìn thấy tại khoảng cách d:   H = 2·d·tan(θv/2)
  θv=70°  →  H ≈ 1,400·d          (d tính bằng studs)
Khoảng cách để chủ thể chiếm tỷ lệ p chiều cao khung:
  d = h_chu_the / (p · 2·tan(θv/2))
Push-in p%:  d_cuoi = d_dau · (1 − p/100)      (Linear, không ease)
FOV ngang khung 9:16:  θh = 2·atan( tan(θv/2) · 9/16 )
```

Bảng tra nhanh (θv = 70°, nhân vật 5,2 studs):

| Cỡ cảnh | Chủ thể chiếm | d (studs) | Ghi chú |
|---|---|---|---|
| Toàn cảnh rộng (thấy bối cảnh) | 20–30% | 12–19 | Mở đầu địa điểm mới |
| Toàn thân | ~75% | ~5,0 | Hiếm dùng, dễ trượt chân lộ |
| **Trung cảnh (chuẩn)** | **45–60%** | **6,2–8,3** | Cỡ cảnh mặc định của phim |
| Cận cảnh | 85–95% | 3,9–4,4 | Chỉ cho câu chốt; kiểm khung **cuối** |
| Đại cận (chi tiết vật) | vật ~50% | tuỳ vật | Bảng giá, bàn tay, ổ khoá |

> Kiểm chứng bằng một lần chụp: đặt camera ở d = 7, FOV 70, nhân vật 5,2 studs → phải thấy người chiếm ~53%
> chiều cao khung. Nếu không khớp, ghi lại hệ số thật của place bạn (có thể do scale nhân vật khác 5,2).
> **Đây là phép đo 2 phút, đừng bỏ qua** — mọi shot card sau đó phụ thuộc nó.

### 4.3. Đặt roll (góc nghiêng) bằng số — cách làm
Máy quay Roblox không có thuộc tính roll; phải bện vào CFrame:
```lua
local cf = CFrame.lookAt(camPos, targetPos)          -- nhìn đúng chủ thể
local roll = math.rad(-11)                            -- âm = nghiêng trái
camera.CFrame = cf * CFrame.Angles(0, 0, roll)
```
Quy ước: roll âm → đường chân trời nghiêng xuống bên trái. **Luôn ghi số roll trong shot card**, và ghi cả
`roll = 0` cho cảnh thẳng — nếu không, "0" sẽ bị hiểu là "tuỳ".

### 4.4. Nguyên tắc bố cục khung dọc
- Mắt ở **40% từ trên**, không phải 1/3 cổ điển (vì phụ đề chiếm đáy).
- **Đường chân trời thấp hoặc cao**, tránh cắt ngang cổ nhân vật.
- Không để **khoảng trống chết** ở nửa dưới: đặt vật tiền cảnh (hàng rào, thùng, bàn) ở 25% dưới.
- Hai nhân vật trong khung dọc: **xếp theo chiều sâu** (một trước một sau, hơi lệch), không đứng ngang vai nhau.
- Cảnh cận trong khung dọc: **chừa 8–10% phía trên đầu**; nếu push-in thì kiểm **khung cuối**, không kiểm khung giữa
  (bài học **[STUDIO]**: "một cú push-in trên cận cảnh lại kết thúc ở phần thân").

---

## 5. DIỄN XUẤT: từ búp bê thành diễn viên

Bản gốc không để nhân vật đứng cười: **chống nạnh, quay đầu nhìn người kia, đổi nét mặt đúng chữ quan trọng** **[KỂ]**.
Bản của tác giả lần đầu "như con búp bê". Bốn lần thử mới ra: (1) không gì động đậy, (2) quay đầu quá tay thấy cả ót,
(3) tay vung ngược chiều, (4) mới ổn. Đó là **bốn lần trả giá cho một hệ diễn xuất** — ta thừa hưởng miễn phí.

### 5.1. Ba lớp diễn xuất, làm theo thứ tự
| Lớp | Nội dung | Công cụ Roblox | Lỗi đi kèm |
|---|---|---|---|
| **1. Tư thế & cử chỉ** | chống nạnh, dang tay, chỉ, nắm cửa | AnimationTrack (có sẵn hoặc tự tạo bằng IK tay) | Vung tay ngược chiều → do nhầm `LeftUpperArm`/`RightUpperArm`; **luôn render 1 ảnh kiểm trước khi quay** |
| **2. Hướng nhìn & đầu** | nhìn người đối diện, nhìn vật, nhìn máy quay | `Neck`/`Waist` Motor6D + clamp | **Quá 75° là thấy ót** → clamp yaw ±70°, vai xoay thêm tối đa 20° |
| **3. Nét mặt & khẩu hình** | 23 nét mặt, 7 khẩu hình tiếng Việt | `FaceControls` trên đầu kiểu mới (dynamic head) | Đầu cũ chỉ dán decal → không đổi được nét mặt (xem 6.4) |

### 5.2. Bộ khẩu hình tiếng Việt (7 nhóm) **[KỂ + SUY LUẬN]**
Tiếng Việt có 12 nguyên âm nhưng chỉ cần ~7 khẩu hình vì khẩu hình trùng nhau nhiều:

| Nhóm | Âm | Miệng | Tham số gợi ý (tên thuộc tính phải enumerate thực tế) |
|---|---|---|---|
| 1 | a | mở rộng, hàm dưới hạ nhiều | `JawDrop` cao, môi không tròn |
| 2 | ă, â | mở vừa, hơi căng | `JawDrop` vừa |
| 3 | e, ê | mở nhỏ, môi dẹt sang ngang | `JawDrop` thấp + môi kéo ngang |
| 4 | i, y | gần như khép, môi dẹt mạnh | `JawDrop` rất thấp + kéo ngang mạnh |
| 5 | o, ô, ơ | mở vừa, môi tròn | `MouthPucker` vừa |
| 6 | u, ư | mở nhỏ, môi tròn chặt | `MouthPucker` mạnh + `JawDrop` thấp |
| 7 | m, b, p (đóng môi) | hai môi khép | `MouthClose` = 1 |

Phụ âm còn lại (t, n, ng, l, s, x, ch, tr…) dùng **khẩu hình mở nhỏ mặc định** — cố mô phỏng từng phụ âm sẽ
làm miệng nhấp nháy giả tạo.

> **Cách làm đúng:** trước khi viết bảng điều khiển, cho Claude Desktop **enumerate** các thuộc tính thật của
> `FaceControls` trong place đó và in ra danh sách. Không đoán tên thuộc tính. Sau đó ánh xạ 7 nhóm vào đúng tên.

### 5.3. Lịch diễn: nét mặt đổi **trên đúng chữ**, không đổi giữa câu
Quy tắc **[STUDIO]**: *"Nét mặt đổi trên chữ tạo ra nó; cử chỉ bắt đầu trên một chữ."* Trong shot card, mỗi thay đổi
phải gắn với **chỉ số từ** (word index), không gắn với giây — vì giây sẽ trôi khi bạn cắt lại audio.

### 5.4. Cái bẫy chết người: ghi vào thuộc tính không cho ghi
**[KỂ]** Lần thử 1: "Claude ghi vào một chỗ Studio không cho ghi, lỗi đó làm đứng luôn cả phần nét mặt."
Đây là lỗi Luau kinh điển: **một phép gán vào thuộc tính read-only ném lỗi và giết toàn bộ hàm phía sau**.
Cách viết đúng, đưa thẳng cho Claude Desktop:

```lua
-- Bọc từng phép ghi. Không bao giờ để một thuộc tính sai giết cả cảnh.
local function trySet(obj, prop, value)
    local ok, err = pcall(function() obj[prop] = value end)
    if not ok then warn(("[act] KHONG GHI DUOC %s.%s = %s | %s"):format(obj:GetFullName(), prop, tostring(value), tostring(err))) end
    return ok
end
```
Và: **duy trì một danh sách trắng** (whitelist) các thuộc tính đã chứng minh ghi được trên loại đầu/nhân vật đó,
ghi vào sổ lỗi. Mỗi lần đổi loại đầu, chạy lại một bài test ghi 1 thuộc tính/nét mặt.

### 5.5. Đồng bộ miệng với giọng: dùng dữ liệu, đừng dùng tai
Claude không nghe được file WAV. Vì vậy **phải chuyển âm thanh thành dữ liệu thời gian** trước:
- Bạn (hoặc studio) đã có `align.py` + `words.json` cho WAV: danh sách từ kèm mốc thời gian. Đây chính là
  thứ cần cho lip sync và phụ đề — **một nguồn, hai用途**, không bao giờ lệch nhau.
- Khẩu hình suy ra từ **chữ cái**, không từ biên độ âm thanh: mỗi từ → chuỗi khẩu hình theo nguyên âm → nội suy
  trong khoảng thời gian của từ đó. Cách này chạy được cả khi Claude không nghe.

---

## 6. SỔ LỖI — 30 lỗi, nguyên nhân thật, cách phát hiện, cách sửa

Cột "Phát hiện" là thứ biến sổ này thành công cụ: **lỗi không phát hiện được thì không sửa được**.
Ưu tiên tuyệt đối: lỗi làm **câu chuyện khó hiểu** trước, lỗi thẩm mỹ sau.

| # | Triệu chứng | Nguyên nhân thật | Cách phát hiện | Cách sửa |
|---|---|---|---|---|
| 1 | Chân nhân vật lún đất (1,5–2 studs), ngập tới đầu gối | Đặt nhân vật theo **điểm giữa người** (HumanoidRootPart) mà tưởng là chân | So `y` của bàn chân thật với mặt đứng | Đo từ **đáy bàn chân** xuống mặt đứng rồi nhấc lên; **cộng thêm chiều cao sàn** (hiên nhà, sàn cửa hàng) |
| 2 | Đứng trên hiên/sàn càng lún | Claude đo mặt đất, quên sàn | Danh sách part có `CanCollide` cao hơn ground | Raycast xuống từ đỉnh đầu, lấy **điểm chạm đầu tiên**, không dùng `y=0` |
| 3 | Cứ 3 khung có 2 khung lặp | Chrome/che khuất làm Windows hạ ưu tiên vẽ | Đo frame-diff 3 khung liên tiếp | Studio foreground, đo FPS ≥58, quay lại |
| 4 | Gọi tool mà "không có gì xảy ra" | Mã phiên cũ | Không có lỗi trả về | `list_sessions` mỗi lượt, chọn đúng phiên |
| 5 | Tải asset báo không có quyền (cả đồ free) | Quyền/RBAC của Roblox | Lỗi từ `LoadAsset` | Chuỗi A→D mục 3.4, sau đó gỡ script + neo |
| 6 | Nhà tự rơi ra từng mảnh | Model tải về chưa neo | Part có `Anchored = false` | Neo toàn bộ; nếu cần vật lý thì weld vào phần neo |
| 7 | Dán mặt vào là **cả đầu trắng bệch** | Ảnh mặt có **nền ca-rô trong suốt đã vẽ vào hình** (không phải alpha thật) | Xem 4 góc ảnh | Chỉ dùng ảnh có alpha thật; hoặc nhuộm màu da (thêm được 4/63 mặt) **[KỂ]** |
| 8 | Không đủ mặt để diễn | Kho mặt free: thử 63, chỉ 4 dán được **[KỂ]** | Đếm | Chuyển sang **đầu kiểu mới + `FaceControls`** — nét mặt chỉnh bằng code |
| 9 | Mặt ai cũng cười một kiểu | Dùng texture mặt tĩnh | Xem 3 shot bất kỳ | Bỏ texture, dùng hệ nét mặt (mục 5.1) |
| 10 | Bầu trời bị sương che, không thấy mây hoạt hình | `Atmosphere` (Density > 0) phủ lên skybox | Tắt thử `Atmosphere` | Giảm/tắt Density hoặc bỏ Atmosphere cho cảnh cần mây giấy |
| 11 | Nhân vật đứng như búp bê | Thiếu lớp diễn xuất | Xem 5 shot liên tiếp: có ai làm gì không? | Mục 5: tư thế + nhìn + miệng theo chữ |
| 12 | Cả hàm diễn xuất đứng im | Một phép gán read-only ném lỗi giết cả script | Log `warn` | `pcall` từng phép ghi (mục 5.4) |
| 13 | Quay đầu quá tay, thấy cả ót | Không clamp góc | Xem khung cuối của cú quay | Clamp yaw ±70°, vai xoay thêm ≤20° |
| 14 | Tay vung ngược chiều | Nhầm trái/phải trong rig | Render 1 ảnh có cả hai tay | Đối chiếu tên Motor6D; kiểm 1 khung trước khi quay |
| 15 | Bố nhỏ hơn con; miệng lòi răng trẻ con | Scale và đầu không nhất quán | Đo chiều cao từng nhân vật | `Model:ScaleTo()` theo chiều cao mục tiêu; thay đầu đồng bộ; ghi bảng chiều cao |
| 16 | Nhà vàng không có gạch, đường không có cát | Không phủ vật liệu theo vùng | Nhìn 1 khung | Gán vật liệu theo **quy tắc vùng** (cát: đường; đất: sân; gạch: từng nhà), không gán tay từng part |
| 17 | Ra ngoài về, màn hình tắt, lần quay treo | Sleep/display off → Studio ngừng vẽ | Không có gì xảy ra | Nhích chuột trước khi quay; tắt sleep trong Power settings |
| 18 | Lọt 33 khung màu hồng | **Part đánh dấu cảnh / SelectionBox** bị quay vào | Quét mọi khung tìm magenta | Ẩn marker trước khi quay; đặt marker ở `Folder` bị `Destroy` lúc capture; đặt camera xa lớp marker |
| 19 | Bồn cầu/vật quay lưng | Model không có quy ước mặt trước | Chụp 1 ảnh trước khi quay | Quy ước -Z là trước; kiểm bằng ảnh; sửa 2 phút |
| 20 | Góc nghiêng lệch trung bình 11° | "Ước lượng bằng mắt" | Đo góc đường chân trời từng cảnh | Đặt roll bằng **số** trong shot card, mục tiêu lệch ≤0,5° |
| 21 | Đứa nhỏ đi mà đứng yên tại chỗ | Không có quãng đường / tốc độ sai | Đếm bước trong bản gốc | Đếm bước/giây trong bản gốc → `WalkSpeed = bước·sải`; bản gốc nhanh gấp đôi thì đặt gấp đôi |
| 22 | Video ra nằm ngang | Quay màn hình ngang | Xem metadata | Device Emulator dọc (mục 3.5) |
| 23 | Cảnh đêm nhìn như ban ngày | Ambient trời quá sáng | Đo độ sáng trung bình khung | Đặt `Lighting.Ambient` thấp, dùng đèn điểm có chủ đích, kiểm mặt vẫn đọc được |
| 24 | Mặt tối thui | Ngược lại mục 23: không có key light | Xem cận cảnh | Key từ phía máy quay, thêm fill 30–40%; đừng để mặt dưới 1/3 sáng |
| 25 | Tóc ông Sáu biến mất | Thay đầu làm mất Accessory | So ảnh trước/sau | Gắn lại tóc bằng `Attachment`/`Weld` sau khi đổi đầu |
| 26 | Phụ đề ghi sai | Lấy từ ASR tự động | So phụ đề với kịch bản | Phụ đề sinh từ **chính `words.json`** của WAV đã duyệt |
| 27 | Áo có logo Roblox | Asset toolbox có decal thương hiệu | Xem ngực nhân vật | Xoá `Decal`/`Texture` lạ; hoặc đổi màu phẳng |
| 28 | Cảnh tĩnh, khung trống | Thiếu chuyển động và vật trang trí | frame-diff + mật độ cạnh **[STUDIO]** | Push-in 15–25%/cảnh; thêm ≥2 prop trong cảnh >1,5 s; đám đông 2–3 lớp |
| 29 | Khoảng lặng chết trong giọng TTS | TTS chèn nghỉ dài (trung vị 0,56 s vs mục tiêu 0,36 s) **[STUDIO]** | Script đo khoảng lặng | `tighten_pauses.py` rồi align lại |
| 30 | Claude đốt token kinh khủng | Đọc lại toàn bộ, dựng lại từ đầu | Đếm lượt/token | Shot card dữ liệu, việc nhỏ, sửa tối thiểu, 1 digest dự án |

---

## 7. QUY TRÌNH 9 BƯỚC (có cổng duyệt) — bản áp cho dự án của bạn

Mỗi cổng ✋ là chỗ **dừng lại**, không chạy tiếp. Đây là cách duy nhất để không đốt 17 giờ.

| # | Bước | Ai làm | Sản phẩm | Cổng |
|---|---|---|---|---|
| 1 | **Đề tài & tiêu đề** | tôi | 10 tiêu đề + thế giới một dòng + nhân vật lạ | ✋ bạn chọn 1 |
| 2 | **Kịch bản** | tôi | 370–435 từ, 49–68 câu, kiểm bằng số | ✋ bạn duyệt |
| 3 | **Giọng đọc** | bạn (thu) | WAV + `words.json` (align) | ✋ bạn nghe |
| 4 | **Đo WAV & chia cảnh** | tôi | bảng nhịp, số cảnh, mục tiêu độ dài cảnh | ✋ |
| 5 | **Shot card** | tôi | CSV/MD có toạ độ, FOV, roll, quỹ đạo, từ khoá diễn xuất | ✋ |
| 6 | **Bối cảnh & tài nguyên** | Claude Desktop | set, prop, nhân vật, vật liệu | — |
| 7 | **Quay** | Claude Desktop | clip từng cảnh + kiểm FPS/khung lặp | — |
| 8 | **Ghép + phụ đề + nhạc + SFX** | tôi (kịch bản/SFX) + Claude Desktop | bản cắt | ✋ bạn nghe |
| 9 | **QA từng khung & sửa** | tôi | báo cáo số + danh sách sửa | ✋ |

**Ngân sách thực tế [KỂ, quy đổi]:** ~2 lượt Claude cho mỗi cảnh khi không có shot card; với shot card dữ liệu
+ một module thi hành cố định, mục tiêu là **1 lượt cho 8–12 cảnh**. Phim 2 phút ≈ 60–77 cảnh.

---

## 8. ĐO LƯỜNG: cây thước của bạn (tôi viết được ngay trong workspace này)

Không có thước thì mọi thứ trên chỉ là ý kiến. Bộ đo tối thiểu, tất cả đều tính được bằng Python thuần:

| Chỉ số | Cách đo | Ngưỡng mục tiêu |
|---|---|---|
| Độ dài cảnh | frame-diff > ngưỡng → cắt | TB 1,4–1,6 s; p95 < 4 s |
| Máy quay có chuyển động | phương sai chuyển động nền giữa 2 khung | ≥ 90% số cảnh |
| Độ "sống" của khung | frame-diff trung bình toàn phim | mục tiêu ~9–10 (thang riêng của studio) |
| Khung lặp | 3 khung liên tiếp giống nhau | 0 |
| Khung màu hồng/marker | đếm pixel magenta | 0 |
| Vị trí mắt | phát hiện vùng da/mặt trong khung | 38–43% từ trên |
| Góc nghiêng | độ nghiêng đường chân trời | |roll TB| 5–15°, lệch chuẩn thấp |
| Mật độ chi tiết | tỷ lệ cạnh (Sobel nhẹ) | ≥ 13% |
| Nhịp đọc | khoảng lặng từ WAV | trung vị ≤ 0,36 s |
| Độ sáng mặt | độ sáng trung bình vùng mặt | không tối hơn nền quá 30% |

Hiện workspace **không có ffmpeg/numpy** — muốn tôi dựng bộ đo này, cần cài (`pip install numpy opencv-python-headless`
hoặc `imageio-ffmpeg`). Tôi sẽ hỏi trước khi cài, đúng như hồ sơ dự án yêu cầu.

---

## 9. TỪ ĐIỂN ROBLOX ↔ ĐIỆN ẢNH (để nói chuyện với Claude Desktop mà không bị hiểu sai)

| Điện ảnh | Roblox | Ghi chú |
|---|---|---|
| Ống kính / tiêu cự | `Camera.FieldOfView` (**FOV dọc**, mặc định 70) | FOV nhỏ = tele; 65–75 = "mặc định Studio" |
| Dolly in/out | đổi khoảng cách camera–chủ thể, **Linear** | Không dùng `EasingStyle` mềm |
| Lia ngang | dịch `camera.CFrame.Position` theo trục phải | Ghi tốc độ studs/giây |
| Góc nghiêng | `cf * CFrame.Angles(0,0,math.rad(roll))` | Không có thuộc tính roll |
| Cảnh = đơn vị dựng | một `Folder` chứa actor + marker + camera path | Marker **phải ẩn** khi capture |
| Diễn viên | Model R15 + `Humanoid` | Cao 5,2 studs; mắt ~4,6–4,8 |
| Nét mặt | `FaceControls` trên đầu kiểu mới | Enumerate thuộc tính thật, đừng đoán |
| Vật liệu | `Material` + `MaterialVariant` + `Color` | Vật liệu theo vùng, không theo part |
| Sương/mây | `Atmosphere.Density`, `Sky` | Density > 0 che mất mây hoạt hình |
| Nhạc/SFX | `Sound` + `SoundGroup` | WAV Windows **không** phát trực tiếp được trong `Sound` — phải qua Roblox asset hoặc ghép sau |
| Quay phim | công cụ quay của Studio / Device Emulator dọc | Đo FPS ≥58 trước khi quay |

---

## 10. NHỮNG ĐIỀU TÔI SẼ KHÔNG LÀM (và vì sao điều đó bảo vệ bạn)

1. **Không hứa view.** Tác giả video nói thẳng: kênh tham chiếu có hơn 10 triệu view **vì câu chuyện hay, không vì
   công cụ**. Tôi cũng sẽ không hứa.
2. **Không chép.** Không dùng lại thế giới/nhân vật/câu chuyện của kênh mẫu. Bài thử "dựng lại 30 giây" của tác giả
   là để **học**, không đăng — nếu ta làm bài tập tương tự, ta cũng làm đúng như vậy và nói rõ.
3. **Không nói "đã kiểm tra" khi chưa đo.** Mọi câu về chất lượng phải kèm một số hoặc một khung hình tôi/bạn đã xem.
4. **Không tự cài, tự tải, tự ghi lên máy bạn.** Hỏi trước. Máy bạn gần đầy ổ đĩa.
5. **Không đặt lại mã phiên Studio cũ.** Liệt kê, chọn, hỏi.

---

## 11. VIỆC TIẾP THEO — chọn một

- **A.** Viết **shot card mẫu hoàn chỉnh** cho 30 giây đầu của một cảnh đã có (HorrorTestScene: Hallway → Room → Door),
  kèm toạ độ/FOV/roll/máy quay để Claude Desktop thi hành ngay.
- **B.** Viết **module Luau "shot runtime"**: một ModuleScript đọc bảng shot card và tự chạy camera + diễn xuất.
  Đây là đòn bẩy giảm token lớn nhất (mục 7), và là thứ hạ tầng mà transcript phải mất 17 giờ mới có.
- **C.** Dựng **bộ đo** (mục 8) để chấm bản của bạn so với bản mẫu — cần cài thêm thư viện, sẽ hỏi trước.
- **D.** Chạy **bước 1–2** (10 tiêu đề + kịch bản 370–435 từ) cho video tiếp theo.
- **E.** Nâng cấp **`blocky-3d-story-video.skill`** thành bộ skill hai nhánh: nhánh Three.js/Remotion (đã có)
  + nhánh Roblox Studio/MCP (tài liệu này là hạt giống).

---

*Tài liệu này cố ý không chứa lời động viên. Nó chứa số, lỗi và thứ tự công việc.*
