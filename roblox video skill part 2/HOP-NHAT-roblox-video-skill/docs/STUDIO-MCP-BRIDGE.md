# DÙNG GÓI NÀY VỚI ROBLOX STUDIO QUA MCP (và với AI độc lập)

> **Tệp này là tài liệu MỚI của bản hợp nhất, không phải của tác giả hai gói RAR.**
> Hai gói gốc đều **không có một dòng Luau nào** — chúng dựng lại Roblox bằng Three.js trong Remotion.
> Phần dưới đây là cách bắc cầu: gói cấp **luật + số đo + spec**, Studio cấp **khung cảnh thật**.

Nhãn độ tin cậy dùng như `references/00_NGUON-VA-DO-TIN-CAY.md`: `[ĐO-T]` đo trên chính dự án gốc · `[QUY ĐỔI]` tôi tính từ dữ liệu trong gói · `[SUY LUẬN]` tôi suy ra, chưa chạy thử trong Studio.

---

## 0. Phân vai — đừng để AI làm lẫn

| Việc | Gói này quyết | Studio (qua MCP) quyết |
|---|---|---|
| Truyện, nhịp, twist, câu kết | ✅ `R1_STORY.md` | — |
| Số cảnh, độ dài cảnh, kiểu máy quay | ✅ `R2_DIRECTING.md` + hồ sơ kênh | — |
| Vị trí camera thật, FOV, đường đi | ✅ công thức ở §3 | ✅ đặt `Camera.CFrame`, tween |
| Hình khối, tỉ lệ, bảng màu | ✅ `04_SHAPE_GUIDE.md`, `library/` | ✅ dựng Part/Model |
| Thị trấn có những gì | ✅ `R5_TOWN.md` (danh mục thành phần) | ✅ kiểm cái gì đã có trong place |
| Ánh sáng theo giờ | ✅ preset trong `look.ts` `[ĐO-T]` | ✅ `Lighting` + PointLight |
| Nhân vật, biểu cảm | ✅ `R3`, `library/roblox` | ✅ rig, decal mặt |
| Giọng, caption, tiếng | ✅ `R6` + `measurement/tools` | ❌ làm ngoài Studio |
| Cổng kiểm hình học | ✅ định nghĩa 7 cổng | ✅ chạy bằng raycast + ảnh chụp |

**Câu thần chú:** *gói này nói "bao nhiêu và vì sao", Studio nói "ở đâu và bằng gì".*

---

## 1. An toàn trước, tốc độ sau

Trước khi để AI nối Studio làm bất cứ điều gì, chốt 6 điều:

0. **KHÔNG CÀI ĐẶT GÌ.** MCP thường cho AI chạy lệnh hệ thống — đó là cửa để nó "tiện tay" cài Node/Python/ffmpeg, `npm install`, `npx`, tải model, cài plugin Studio, `git clone`. **Tất cả đều bị cấm** (ổ C:, D: của bạn gần đầy). Nếu công cụ AI định dùng cần cài ⇒ coi như *không có* công cụ đó, và nó phải nói ra mình đang thiếu gì. Chi tiết + câu dán cho AI: [`KHONG-CAI-DAT.md`](KHONG-CAI-DAT.md).
1. **Chỉ đọc trước.** Cho phép: liệt kê place, liệt kê instance, đọc thuộc tính `Lighting`, đọc kích thước part. Đây là các tool "read".
2. **Viết / chạy Luau / upload / đổi quyền: phải hỏi từng lần.** Không "always allow".
3. **Không xoá gì** trừ khi bạn chỉ đích danh.
4. **Không upload asset, không publish, không đổi quyền** — kể cả khi AI nói "cần để render".
5. **Ảnh chụp màn hình cũng là hành động** — nói rõ mục đích trước, và không hứa ảnh sẽ lưu ở đâu.

Với AI: *"Bạn là đạo diễn. Bạn được đọc. Muốn ghi thì xin phép. Không tự tạo Place mới."*

---

## 2. Ánh sáng: preset của gói → thuộc tính Studio

Bảng dưới lấy **đúng số đo** trong `code/src/engine/look/look.ts` `[ĐO-T]`. Cột "Studio" là **quy đổi của tôi** `[QUY ĐỔI]` — kiểm lại bằng ảnh chụp, vì engine Three.js và `Lighting` của Roblox không cùng đơn vị.

### 2.1 Số gốc (không diễn giải)

| Preset | Nắng (màu / cường độ / hướng lệch) | Fill trời / đất | Hemi | Ambient | Rim | Bounce | Bóng | Sương |
|---|---|---|---|---|---|---|---|---|
| `rbxsoft` (phố, ngày) | `#fff6ea` / 4.3 / `[8, 9.5, 7.5]` | `#cfe0f5` / `#e2dccf` | 1.4 | `#e8eef8` 0.35 | 0.7 | `#fff2e0` 0.35 | radius 12 | `#d8e6f4` 70–280 |
| `rbxday` (phố, ngày) | như `rbxsoft`, sun 4.7 | như trên | 1.65 | 0.42 | 0.7 | 0.35 | 12 | như trên, **AO 0.75** |
| `rbxdayin` (phòng nhỏ, ngày) | `#fff2df` / 5.2 / `[-2.6, 4.3, -8.2]` | `#e4ecf8` / `#efe4d2` | 2.0 | `#f4f1ec` 0.55 | 0.55 | `#fff0de` 0.9 | 10 | **AO 0.3** |
| `rbxhouse` (nhà đầy đủ, ngày) | `#ffeacc` / 4.6 / `[-2.6, 4.3, -8.2]` | `#dde7f5` / `#d8c2a2` | 1.3 | `#eee8de` 0.28 | 0.45 | `#ffe4c4` 0.4 | 6 | fill thấp để **không đèn đôi** |
| `rbxnight` (phố, đêm) | `#9fb6ff` / 1.5 / `[-7, 10, -6]` | `#3c5296` / `#1a2038` | 0.75 | `#4a5c9a` 0.22 | 0.9 | `#2a3050` 0.1 | 8 | `#1a2546` 30–150, tint nhân vật `#dfe6ff`, bloom 0.75 |
| `rbxkitchen` (phòng, đêm) | `#9fb6ff` / 0.5 | `#7f8fb8` / `#4a3a30` | 0.7 | `#8a90b0` 0.28 | 0.5 | `#ffd9b0` 0.25 | 8 | tint nhân vật `#fff4ea`, bloom ngưỡng 0.9 |

### 2.2 Quy đổi sang Studio

Góc cao mặt trời `[QUY ĐỔI]`: `rbxsoft/rbxday` ≈ **41°** → ClockTime ≈ **8:45 sáng** hoặc **15:15 chiều**; `rbxdayin/rbxhouse` ≈ **27°** → ≈ **7:45** hoặc **16:15**.

| Preset | `Lighting.ClockTime` | `Brightness` | `Ambient` | `OutdoorAmbient` | `ShadowSoftness` | Ghi chú |
|---|---|---|---|---|---|---|
| `rbxsoft` | 8.75 (hoặc 15.25) | ~2 | `#cfe0f5`-tối (khoảng `#8fa3bb`) | ≈ Ambient × 1.6 | 0.6 | `Technology = Future`, bật `EnvironmentDiffuseScale` ~0.6 |
| `rbxday` | 8.75 | ~2.2 | như `rbxsoft` | × 1.6 | 0.6 | thêm `Atmosphere` nhẹ |
| `rbxdayin` | 7.75 | ~2.4 | tối hơn `rbxsoft` ~30 % | thấp | 0.5 | **AO thấp**; chỉ nắng xuyên cửa sổ; tắt đèn phòng |
| `rbxhouse` | 7.75 | ~2.2 | **thấp hơn nữa** | thấp | 0.4 | cửa sổ nhà tự có nắng riêng → **không** thêm fill toàn cục (nếu không sẽ bệt/milky) |
| `rbxnight` | **0** | ~0.6 | `#1a2546` | `#131a30` | 0.8 | nắng/moon chỉ là key lạnh; **hình do practical** (đèn đường vàng `#ffd9a0`, cửa sổ sáng) |
| `rbxkitchen` | 0 | ~0.4 | `#1a2038` | `#131a30` | 0.8 | đèn treo ấm trong phòng là nguồn chính; ngoài cửa sổ vẫn xanh đêm |

Bốn lỗi phải tránh (đã gặp thật trong dự án gốc `[ĐO-T]`, `R4_LIGHT.md`):
1. **Bóng tím** → dùng đúng Ambient/OutdoorAmbient xám-xanh, không tím; kiểm bằng ảnh.
2. **Nắng ấm** → nắng phải gần **trắng**; ấm là ở bounce, không phải ở sun.
3. **"Sáng và tối cùng lúc"** trong phòng ban ngày → AO xuống thấp, tắt đèn, chỉ nắng qua cửa.
4. **Trần nhà bệt trắng** ở nhà đầy đủ → giảm fill toàn cục (`rbxhouse`), đừng cộng đèn.

---

## 3. Máy quay: `K()` → `Camera.CFrame`

Cú pháp của gói: `K(time, ['pos:x,y,z,r'], size, azimuth, elevation, fov, {push, move, lead, dur})` `[ĐO-T]`
- `pos` = điểm được đóng khung (thường là đầu/nhân vật), `r` = bán kính vùng cần thấy
- `azimuth` 0° = camera đứng phía **+z** nhìn về **−z**; `elevation` độ; `fov` là **fov dọc**
- ≥ 2 key = camera **đi** từ key này sang key kia (`dolly` / `arc` / `pan` / `whip`)

**Công thức đổi (dùng được ngay):** `[QUY ĐỔI]`

```
V   = 2 · d · tan(fov/2)          -- chiều cao khung nhìn ở khoảng cách d
d   = (H · m) / (2 · tan(fov/2))  -- H = chiều cao chủ thể, m = hệ số lề
cam = P + d · (sin(a)·cos(e), sin(e), cos(a)·cos(e))
CFrame.lookAt(cam, P)             -- cộng roll nếu cần
```

Hệ số lề `m` `[SUY LUẬN]` (đã dùng ổn ở tỉ lệ 9:16, fov 70°): **CU ≈ 2.2** (đầu), **MS ≈ 3.0** (đến thắt lưng), **FS ≈ 1.5** (toàn thân + lề), **WS ≈ 0.6** (bối cảnh). Ví dụ tính sẵn với avatar Roblox cao **5 studs**, fov 70° (`2·tan35° = 1.40`):

| Cỡ cảnh | V cần thấy (studs) | d (studs) | Đời thực (1 stud ≈ 0.28 m) |
|---|---|---|---|
| CU (đầu) | 2.6 | **1.9** | ~0.5 m |
| MS | 15 | **10.7** | ~3 m |
| FS | 7.5 | **5.4** | ~1.5 m |
| WS | 3.0 | **2.1** → dùng cho cảnh rộng thật thì đặt V = 50–80 studs, d ≈ 36–57 | 10–16 m |

Khuyến nghị thực dụng: **đừng tin bảng, hãy chụp thử** — đặt một avatar ở gốc toạ độ, chạy 4 khoảng cách trên, chụp 4 ảnh, chọn khoảng cách khớp cảm giác "CU/MS/FS/WS" của bạn, rồi ghi lại thành bảng riêng cho dự án.

**Luau giữ camera theo take** (chạy trong `RenderStepped`, không dùng TweenService cho CFrame):

```lua
-- MỌI thay đổi scene/camera phải được người dùng duyệt trước khi chạy.
local RunService = game:GetService("RunService")
local cam = workspace.CurrentCamera
local P0, P1 = Vector3.new(0,3,0), Vector3.new(0,3,-12)   -- điểm ngắm đầu/cuối
local d0, d1 = 1.9, 5.4                                    -- khoảng cách đầu/cuối
local a, e = math.rad(15), math.rad(8)                     -- azimuth, elevation
local fov, dur = 70, 2.1
local t0 = os.clock()

local function pos(P, d)
    return P + d * Vector3.new(math.sin(a)*math.cos(e), math.sin(e), math.cos(a)*math.cos(e))
end

local conn
conn = RunService.RenderStepped:Connect(function()
    local k = math.clamp((os.clock()-t0)/dur, 0, 1)
    k = k*k*(3-2*k)                                        -- ease-in-out (gói: ease-in .51 / out .39)
    local P, d = P0:Lerp(P1, k), d0 + (d1-d0)*k
    cam.CameraType = Enum.CameraType.Scriptable
    cam.FieldOfView = fov
    cam.CFrame = CFrame.lookAt(pos(P, d), P)
    if k >= 1 then conn:Disconnect() end
end)
```

---

## 4. Bảy cổng cứng — bản Studio

Gói định nghĩa 7 cổng chạy **từng khung** trước khi render (`06_CHECKS.md`, `code/src/engine/check/`) `[ĐO-T]`. Studio không có engine đó, nhưng có **raycast**, đủ để dựng lại 5/7:

| Cổng | Nghĩa | Cách kiểm trong Studio |
|---|---|---|
| FLOOR | chân không chạm sàn / chìm sàn | raycast **xuống** từ `HumanoidRootPart`, `distance ≤ 0.3` studs |
| CAMIN | camera ở trong tường/xe/sàn | raycast từ `P` tới `cam`; nếu trúng part khác chủ thể ⇒ **trượt** |
| CAMFACE | camera < 0.5 m (≈1.8 studs) từ đầu đang thấy | kiểm `(cam.Position - head.Position).Magnitude` |
| OCCL | chủ thể bị che ≥ 5 khung | raycast từ cam tới đầu; trúng part khác ⇒ đếm khung |
| FGBLOCK | người phía trước che chủ thể | như OCCL nhưng lọc theo `Humanoid` |
| CROP | đầu/mặt bị cắt bởi mép khung | chiếu đầu về toạ độ màn hình, kiểm lề ≥ 6 % mỗi cạnh |
| LOGIC | người đi xuyên người/vật | kiểm `GetTouchingParts` / khoảng cách AABB ở mỗi khung |

```lua
-- FLOOR + CAMIN, mẫu tối thiểu. Chạy sau khi người dùng duyệt.
local function rayCheck(a, b, ignore)
    local rp = RaycastParams.new()
    rp.FilterType, rp.FilterDescendantsInstances = Enum.RaycastFilterType.Exclude, ignore
    return workspace:Raycast(a, b - a, rp)
end

local hrp = char.HumanoidRootPart
local hit = rayCheck(hrp.Position, hrp.Position - Vector3.new(0, 5, 0), {char})
assert(hit and hit.Distance <= 0.3 + 2.5, "FLOOR: chân không chạm sàn")   -- 2.5 = nửa thân dưới

local blocked = rayCheck(cam.CFrame.Position, hrp.Position, {cam, char})
assert(not blocked, "CAMIN: camera bị chắn bởi " .. (blocked and blocked.Instance:GetFullName() or "?"))
```

**Nhịp kiểm:** mỗi lần đổi take (biên cảnh) chụp 1 ảnh; một video 21 cảnh ⇒ 21 ảnh + 1 contact sheet. Không chụp từng khung — quá chậm và bạn sẽ không xem hết.

---

## 5. Nhân vật

- Lấy tỉ lệ, bảng màu, 12 biểu cảm từ `R3_CHARACTERS.md` + `library/roblox/CHARACTERS.md` `[ĐO-T]`. **Tự dựng lại** theo mô tả, không tải asset của ai.
- Mặt trong Studio: mỗi biểu cảm là **một decal/texture** trên mặt; chuyển bằng cách đổi `Texture`/`Decal.Texture`, **không** dùng `SpecialMesh` để "nhéo" mặt.
- Nói: `words.json` (từ `align.py`) cho biết từ nào ở giây nào. Với video 2 phút có ~400 từ, đừng làm khẩu hình từng từ bằng tay — dùng 4–5 khung miệng lặp theo **âm mở/đóng**, hoặc bỏ khẩu hình và dựa vào caption (gói v3 cũng chỉ làm ở mức "mouth" theo timeline) `[SUY LUẬN]`.
- **Đèn mặt đi theo nhân vật vào mọi cảnh** (key lệch camera ~45°, hơi cao + đèn sau). Đây là lỗi tốn nhiều thời gian nhất của dự án gốc: giám khảo chấm mặt **3/10** trước khi sửa `[ĐO-T]`.

---

## 6. Tiếng, giọng, caption — làm ngoài Studio

Đúng thứ tự, dùng công cụ trong `measurement/tools`:

```
script.txt → (thu giọng) → narration.wav → align.py → words.json
            → voice_check.py --style roblox (đạt?) → tighten_pauses.py → narration cuối
            → mix_audio.py (giọng + bed −11 dB + hiệu ứng) → audio.wav  ← TỰ master −14 LUFS / −1 dBTP
            → render xong: master_audio.py video.mp4 out.wav          ← master CẢ file render nữa
```

Vì sao phải master cả file render: engine gắn hai track `<Audio>` ở unity, không limiter. Đo trên cặp tệp
đang ship của phim 02: **−14.4 LUFS nhưng true peak +2.3 dBTP** — đúng bằng, tức là clip 2.3 dB khi encode.
`master_audio.py` (không cần cài gì) sửa được việc đó ở bước cuối.

Với **tiếng Việt**, xem `README-VI.md` §5 trước khi đặt mục tiêu số từ.

---

## 7. Ghi hình

Gói **không** có công cụ ghi hình Studio, và MCP cũng không biến Studio thành máy render video. Ba đường, chọn theo mức chấp nhận `[SUY LUẬN]`:

1. **Ghi màn hình ngoài** (cách thực tế nhất): chạy camera theo take bằng script, ghi toàn màn hình, cắt lại theo `words.json`. Chất lượng phụ thuộc máy bạn.
2. **Chụp ảnh theo nhịp** qua MCP (mỗi 0.1–0.2 s một ảnh) rồi ghép bằng ffmpeg: chậm, giật, chỉ dùng cho storyboard/animatic — **nhưng rất tốt để duyệt bố cục trước khi ghi thật**.
3. **Dùng engine v3 trong `code/`** để render thẳng ra MP4 (không cần Studio) — bù lại hình không phải in-game thật.

Khuyến nghị: **2 → 1**. Animatic trước, ghi thật sau. Đừng ghi 2 phút video trước khi duyệt 21 khung.

---

## 8. Bàn giao: dán khối này cho AI nối Studio

```
Bạn là đạo diễn hình ảnh cho một video dọc 9:16 làm trong Roblox Studio.
Luật nằm trong gói "roblox-video-skill" tôi đưa. Đọc theo thứ tự:
SKILL.md → references/roblox/R1..R7 → references/06_CHECKS.md → tệp này.

Việc của bạn:
1. Đọc place hiện tại (chỉ đọc): có những gì trong R5_TOWN (đường, nhà, ngã tư, cửa hàng, cột điện, tháp nước)?
   Thiếu gì thì liệt kê, đừng tự dựng trước khi tôi duyệt.
2. Chốt hồ sơ kênh tham chiếu (Noobified / R6Rants / SensBlox) và ghi ra số cảnh + độ dài cảnh mục tiêu.
3. Đặt Lighting theo bảng §2.2 cho đúng giờ của cảnh, rồi chụp 1 ảnh để tôi duyệt.
4. Dựng camera cho 3 cảnh đầu theo công thức §3, chụp 3 ảnh, dừng lại chờ tôi duyệt.
5. Chỉ sau khi tôi duyệt mới làm 21 cảnh còn lại; mỗi cảnh ghi "why:" (lý do có cảnh này).

Quy tắc an toàn: chỉ đọc là mặc định. Mọi thao tác ghi / chạy Luau / upload / đổi quyền
phải hỏi tôi từng lần. Không xoá gì. Không publish. Không tự tạo Place mới.
Không báo "đã xong" khi chưa có ảnh chụp làm bằng chứng.

KHÔNG CÀI ĐẶT (luật cứng): không npm / pip / npx / winget / choco / scoop, không tải ffmpeg, Node, Python,
model AI, Chromium, plugin Studio, installer; không tạo node_modules; không git clone. Ổ C: và D: của tôi
gần đầy. Nếu bạn cần một công cụ phải cài → dừng lại, nói rõ bạn đang thiếu gì, và đề xuất cách làm không cài
(hoặc cách chạy trên máy khác). Chi tiết: docs/KHONG-CAI-DAT.md
```

---

## 9. Sáu chỗ sẽ lệch giữa gói và Studio (biết trước để không hoảng)

| Lệch | Vì sao | Cách xử |
|---|---|---|
| Đơn vị | gói dùng **mét**, Studio dùng **stud** (1 stud ≈ 0.28 m ⇒ thị trấn 400 m ≈ **1,430 studs**) | quy đổi một lần, ghi hằng số đầu script |
| Ánh sáng | Three.js rig ≠ `Lighting` của Roblox | bám **màu + hướng + quan hệ sáng/tối**, đừng bám số tuyệt đối |
| Hậu kỳ | bloom/DOF/vignette của gói không có sẵn | dùng `Bloom`, `DepthOfField`, `ColorCorrection` hoặc làm ở khâu dựng phim |
| Bóng | Roblox bóng cứng hơn | `ShadowSoftness` + `Technology = Future` |
| Khẩu hình | gói có timeline từng từ, Studio không | 4–5 khung miệng hoặc bỏ, dựa caption |
| Ghi hình | không có trong gói | ghi màn hình ngoài (§7) |

---

## 10. Checklist trước khi nói "xong"

- [ ] Truyện theo `R1`: luật 1 câu ≤ 12 từ, nói trước 5 s, giá phải trả trước 10 s, twist thấy trong 1 hình, câu cuối gọi lại luật
- [ ] Đã chốt **một** kênh tham chiếu; số cảnh và độ dài cảnh khớp cột của kênh đó
- [ ] Mọi cảnh có `why:`
- [ ] Đèn: bóng xám (không tím), nắng trắng, không đèn đôi, mặt không bệt
- [ ] Mặt có key lệch 45° + đèn sau ở **mọi** cảnh
- [ ] 5/7 cổng đã kiểm bằng raycast ở biên cảnh; có contact sheet để xem bằng mắt
- [ ] Giọng: đo bằng `voice_check.py`; caption khớp `words.json` (kiểm bằng `verify_final.py` nếu có video)
- [ ] Bed nhạc thấp hơn giọng ≥ 10 dB; master ~−14 LUFS
- [ ] Không câu nào trùng 5 từ liền với mẫu (`script_check.py`)
- [ ] Điểm QA ≥ 85 (70 % đo + 30 % mắt người)
