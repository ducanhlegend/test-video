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
