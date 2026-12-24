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
