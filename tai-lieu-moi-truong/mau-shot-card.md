# MẪU SHOT CARD — dữ liệu để Claude Desktop thi hành, không phải để nó suy luận

Mục tiêu của file này: **Claude không phải nghĩ.** Mỗi dòng là một mệnh lệnh đủ tham số để dựng một cảnh,
đo được, kiểm được. Đây là thứ biến "2 lượt Claude/cảnh" thành "1 lượt cho 8–12 cảnh".

---

## 1. Công thức (dùng chung, θv = FOV dọc, studs)

```
H  = 2 · d · tan(θv/2)                 chiều cao khung nhìn thấy tại khoảng cách d
   θv = 70° → H ≈ 1,400 · d

d  = h_chu_the / (p · 1,400)           p = tỷ lệ chiều cao khung mà chủ thể chiếm

Mắt ở 40% từ mép trên (≈10% trên tâm khung):
   y_target = y_mat − 0,10 · H = y_mat − 0,140 · d        (với θv = 70°)

Push-in Linear:  d_cuoi = d_dau · (1 − p_push/100)
Roll:            camera.CFrame = CFrame.lookAt(pos, target) * CFrame.Angles(0, 0, math.rad(roll))
FOV ngang 9:16:  θh = 2·atan( tan(θv/2) · 9/16 )   → θv=70° ⇒ θh ≈ 43,5°
```

**Đo hệ số thật của place một lần:** đặt camera d = 7, θv = 70, nhân vật cao 5,2 studs → phải thấy nhân vật chiếm
≈ 53% chiều cao khung. Không khớp thì ghi hệ số thật vào đây: `hệ số = ______`.

---

## 2. Lược đồ shot card (cột cố định)

| Cột | Kiểu | Nghĩa | Bắt buộc |
|---|---|---|---|
| `id` | chuỗi | `01a`, `01b`… theo thứ tự dựng | ✔ |
| `cue_word` | số nguyên | chỉ số từ **đầu tiên** của cảnh trong `words.json` (đếm từ 0) | ✔ |
| `dur` | giây | độ dài mục tiêu | ✔ |
| `set` | chuỗi | tên bối cảnh trong place | ✔ |
| `subject` | chuỗi | nhân vật/vật là chủ thể | ✔ |
| `shot` | `WIDE/MED/CU/DETAIL` | cỡ cảnh | ✔ |
| `cam_pos` | `x,y,z` | vị trí máy (studs, hệ toạ độ place) | ✔ |
| `cam_target` | `x,y,z` | điểm nhìn | ✔ |
| `fov` | độ | 65–75 | ✔ |
| `roll` | độ | âm = nghiêng trái; **ghi 0 nếu thẳng** | ✔ |
| `move` | `dolly/apart/track/fixed` | loại chuyển động | ✔ |
| `move_from`,`move_to` | `d` hoặc `x,z` | đầu và cuối, **Linear** | ✔ nếu move ≠ fixed |
| `act` | `tư thế@word; gaze@word; face@word` | diễn xuất, gắn **chỉ số từ** | ✔ |
| `face_at` | `%` | vị trí mắt mục tiêu (mặc định 40) | |
| `sfx` | danh sách | âm thanh + từ neo | |
| `sub` | chuỗi | phụ đề của cảnh | |
| `fix` | chuỗi | lỗi đã biết của cảnh này (từ sổ lỗi mục 6) | |
| `check` | chuỗi | điều phải kiểm sau khi quay | ✔ |

---

## 3. Ví dụ đã điền — 5 cảnh đầu của HorrorTestScene

Giọng đọc đã duyệt (5,75 s): *"Tôi nghe thấy tiếng cửa mở sau lưng. Nhưng trong căn nhà này… lẽ ra chỉ có mình tôi."*
Từ: `Tôi(0) nghe(1) thấy(2) tiếng(3) cửa(4) mở(5) sau(6) lưng(7) | Nhưng(8) trong(9) căn(10) nhà(11) này(12) lẽ(13) ra(14) chỉ(15) có(16) mình(17) tôi(18)`
Nhân vật: mắt `y = 4,7`; sàn `y = 0`; hành lang chạy theo trục Z, nhân vật ở `(0, 0, 0)`, mặt hướng `+Z`, cửa ở `(0, 0, 9)`.

| id | cue | dur | shot | cam_pos | cam_target | fov | roll | move | act | sub | fix | check |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 01a | 0 | 1,6 | WIDE | `0, 6.2, -16` | `0, 2.46, 0` | 70 | −9 | dolly 16,0 → 13,6 | — | Tôi nghe thấy tiếng cửa mở sau lưng. | #18 ẩn marker; #3 đo FPS | nhân vật ~23% khung, không cắt đầu |
| 01b | 3 | 1,5 | MED (OTS) | `-2.4, 4.9, -7.6` | `0, 3.64, 0` | 70 | +7 | dolly 7,6 → 5,93 | gaze: nhìn về cửa @5 | tiếng cửa mở sau lưng | #13 clamp đầu ±70° | khung **cuối** vẫn thấy cả đầu |
| 01c | 5 | 1,4 | MED đảo | `2.2, 4.8, 6.9` | `0, 3.72, 0` | 70 | −6 | dolly 7,0 → 5,6 | face: sợ @5; tay: nắm cửa @5 | …sau lưng. | #14 kiểm tay trái/phải | tay nắm đúng cạnh cửa |
| 01d | 7 | 0,8 | DETAIL | `1.1, 3.3, 10.6` | `0, 3.2, 9.2` | 70 | +12 | dolly 1,7 → 1,56 | — | (im) | #19 kiểm hướng mặt trước cửa | tay nắm chiếm ~45% khung |
| 01e | 8 | 1,2 | CU | `0, 4.85, -4.2` | `0, 4.11, 0` | 70 | −5 | dolly 4,2 → 3,86 | face: hoang mang @8; miệng theo chữ | Nhưng trong căn nhà này… | #24 kiểm độ sáng mặt | mắt ở 40%, chừa 8% trên đầu |

> 5 cảnh / 6,5 s. Cắt ở `tiếng`, `mở`, `sau lưng`, `Nhưng` — tức là **cắt trên chữ**, không cắt theo giây.
> Tổng 6,5 s > 5,75 s audio: giữ 0,7 s cuối làm đuôi lặng (mắt nhân vật còn diễn) — theo mẫu, `endHoldFrames ≈ 21 @30fps`.

---

## 4. Bản CSV để dán vào repo dự án

```csv
id,cue_word,dur,set,subject,shot,cam_pos,cam_target,fov,roll,move,move_from,move_to,act,face_at,sfx,sub,fix,check
01a,0,1.6,hallway,actor,WIDE,"0,6.2,-16","0,2.46,0",70,-9,dolly,16.0,13.6,,40,,"Tôi nghe thấy tiếng cửa mở sau lưng.","#18 ẩn marker","nhân vật 23% khung"
01b,3,1.5,hallway,actor,MED,"-2.4,4.9,-7.6","0,3.64,0",70,7,dolly,7.6,5.93,"gaze:cua@5",40,,,"#13 clamp ±70","khung cuối còn đầu"
01c,5,1.4,hallway,actor,MED,"2.2,4.8,6.9","0,3.72,0",70,-6,dolly,7.0,5.6,"face:so@5;hand:nam_cua@5",40,,"…sau lưng.","#14 kiểm tay","tay đúng cạnh cửa"
01d,7,0.8,hallway,door_handle,DETAIL,"1.1,3.3,10.6","0,3.2,9.2",70,12,dolly,1.7,1.56,,40,,,"#19 hướng cửa","handle 45% khung"
01e,8,1.2,hallway,actor,CU,"0,4.85,-4.2","0,4.11,0",70,-5,dolly,4.2,3.86,"face:hoang_mang@8;lip:auto",40,,"Nhưng trong căn nhà này…","#24 sáng mặt","mắt 40%, chừa 8% đầu"
```

---

## 5. Phụ lục Luau — bộ thi hành tối thiểu (Linear, không ease, roll bằng số)

```lua
-- Đặt trong ServerScriptService hoặc chạy trực tiếp qua MCP. Mọi phép ghi đều bọc pcall (sổ lỗi #12).
local RunService = game:GetService("RunService")
local cam = workspace.CurrentCamera

local function trySet(o, p, v)
    local ok, err = pcall(function() o[p] = v end)
    if not ok then warn(("[shot] KHONG GHI DUOC %s.%s | %s"):format(o:GetFullName(), p, tostring(err))) end
    return ok
end

-- pos/target: Vector3; d0,d1: khoảng cách đầu/cuối; rollDeg: số; dur: giây
local function playShot(pos, target, d0, d1, rollDeg, fov, dur)
    trySet(cam, "FieldOfView", fov)
    local dir   = (target - pos).Unit
    local roll  = CFrame.Angles(0, 0, math.rad(rollDeg))
    local t0    = os.clock()
    local conn
    conn = RunService.RenderStepped:Connect(function()
        local a = math.clamp((os.clock() - t0) / dur, 0, 1)   -- LINEAR, không ease
        local d = d0 + (d1 - d0) * a
        local p = target - dir * d
        cam.CameraType = Enum.CameraType.Scriptable
        cam.CFrame = CFrame.lookAt(p, target) * roll
        if a >= 1 then conn:Disconnect() end
    end)
    return dur
end

-- Kiểm FPS trước khi quay (sổ lỗi #3): yêu cầu >= 58
local function fpsOver(seconds)
    local n, t0 = 0, os.clock()
    local c; c = RunService.RenderStepped:Connect(function() n += 1 end)
    task.wait(seconds); c:Disconnect()
    return n / (os.clock() - t0)
end
print(("FPS = %.1f"):format(fpsOver(2)))
```

**Quy tắc khi dùng:** `dur` lấy từ shot card; nếu audio dài hơn tổng `dur` thì **không kéo dài cảnh** —
thêm một cảnh, hoặc cắt bớt chữ. Cảnh dài quá 4 s là dấu hiệu kịch bản chưa chia đủ nhịp.

---

## 6. Checklist sau mỗi lần quay (5 mục, 2 phút)

- [ ] FPS đo được ≥ 58 ngay trước khi quay.
- [ ] 3 khung liên tiếp **không trùng nhau**.
- [ ] Không có khung màu hồng / marker / UI lọt vào.
- [ ] Khung **cuối** của mọi cận cảnh vẫn thấy trọn đầu.
- [ ] Chân nhân vật chạm đúng **mặt đứng thật** (kể cả sàn hiên, sàn cửa hàng).
