# HOẠT HÌNH HAY ROBLOX STUDIO? — trả lời dứt khoát

> Câu hỏi gốc: *"Đây là short hoạt hình cho YouTube, nên không làm trên Roblox Studio được; chỉ dùng AI độc lập thôi, đúng không?"*
>
> **Trả lời ngắn:** Nửa đầu **đúng** — Studio không cần và không nên dùng.
> Nửa sau **chưa chính xác** — "AI độc lập" không tự render ra video. Cần **ba loại việc**, và AI chỉ làm được việc thứ nhất.

---

## 1. Vì sao Studio sai công cụ (không phải "không làm được", mà là "làm thì lỗ")

Studio là **engine làm game**. Một short hoạt hình kể chuyện cần: khung hình nhất quán, nhịp cắt, lời kể, phụ đề.
Studio cho bạn: vật lý, va chạm, mạng nhiều người, hệ thống quyền — những thứ short 60 giây **không dùng đến**.

| Việc của bạn | Studio làm thế nào | Cái giá phải trả |
|---|---|---|
| Nhân vật hoạt hình 2D | phải dựng 3D hoặc dán decal lên part | mất 1–2 ngày chỉ để có 1 nhân vật "tạm được" |
| Mặt nhân vật biểu cảm | rig + animation, hoặc hoán đổi texture | mỗi biểu cảm là một lần rig/texture |
| Camera "điện ảnh" | gắn camera vào part, viết script | quay chậm, khó canh khung 9:16 |
| Xuất video | phải quay bằng phần mềm ngoài | chất lượng phụ thuộc máy, dễ rung |
| Chia sẻ cho người khác dựng tiếp | file place, version, quyền | phức tạp hơn một thư mục asset |

**Kết luận:** Studio biến một việc **1–2 giờ** (sinh ảnh + dựng) thành việc **1–2 ngày**, và kết quả trông như
một game chụp màn hình, không như phim hoạt hình.

---

## 2. "Chỉ dùng AI độc lập" — chỗ này chưa đúng

AI trong chat **không render ra pixel**. Nó tạo ra *quyết định*: truyện, nhịp, câu chữ, bố cục, prompt.
Pixel do ba thứ khác tạo ra:

| # | Việc | Ai/cái gì làm | Có tính tiền? |
|---|---|---|---|
| 1 | Truyện · script · 9 nhịp · sổ ngôi kể · shot list · prompt ảnh · kiểm số | **AI trong chat** (gói này) | không |
| 2 | **Sinh ảnh** (khung hình thật) | công cụ tạo ảnh AI bạn đang có | thường có hạn mức miễn phí, sau đó trả phí |
| 3 | **Dựng + tiếng + phụ đề + xuất** | app có sẵn trên máy/điện thoại (CapCut, Clipchamp, Canva, DaVinci…) | bản miễn phí đủ dùng |

Nói cách khác: **AI làm 80 % phần khó (quyết định), bạn bấm 20 % phần tay (sinh ảnh + dựng).**
Gói này không hứa "một câu lệnh ra video" — không công cụ nào làm được thế mà vẫn ra video *hay*.

---

## 3. Ba đường sản xuất

| | **Đường A — Ảnh tĩnh + 2.5D** ★ | Đường B — AI video | Đường C — dựng bằng code |
|---|---|---|---|
| Cần | công cụ ảnh + app dựng | công cụ sinh video AI | Node.js + thư viện dựng phim (~1 GB đĩa) |
| Nhân vật nhất quán | **tốt** — bạn duyệt từng ảnh | kém — mặt trôi giữa các cảnh | tốt, nhưng phải viết code vẽ |
| Thời gian / short 60 s | 2–4 giờ | 1–3 giờ + tiền | 1–2 ngày (lần đầu: 1 tuần) |
| Kiểm soát nhịp | tuyệt đối | thấp (model tự chọn chuyển động) | tuyệt đối |
| Rủi ro | ảnh đẹp nhưng "tĩnh" nếu không làm chuyển động | tốn tiền, không sửa được chi tiết | vi phạm LUẬT 0, tốn đĩa |
| Khuyên | **dùng** | dùng khi cần cảnh chuyển động phức tạp và đã có tài khoản | **không** dùng lúc này |

**Cách chọn trong 10 giây:**
- Có công cụ ảnh AI + một app dựng → **A**.
- Cần cảnh người đi, nước chảy, tay cầm vật chuyển động → **B** cho *riêng cảnh đó*, còn lại vẫn A.
- Muốn "làm tất cả bằng code" → **C**, và đọc `docs/KHONG-CAI-DAT.md` trước.

---

## 4. Khi nào *có thể* dùng Studio (cho công bằng)

Chỉ 3 trường hợp, và cả 3 đều **không phải** hoạt hình kể chuyện 2D:

1. Bạn đã có sẵn thế giới/nhân vật Roblox và muốn làm phim **trong** thế giới đó (machinima).
2. Bạn muốn short **mô phỏng game** — thì đó là thể loại gameplay, không phải hoạt hình.
3. Bạn đã thành thạo Studio hơn mọi app dựng phim, và chấp nhận mất 1–2 ngày/ short.

Nếu rơi vào 1 trong 3: **vẫn dùng được gói này** cho truyện/ngôi kể/nhịp/shot list — chỉ thay chặng 7
(sinh ảnh → dựng trong Studio). Mọi luật về kể chuyện không đổi.

---

## 5. Gói này làm gì và không làm gì

**Làm:**
- Biến một ý tưởng thành **bộ hồ sơ dựng được**: truyện 9 nhịp, script có marker ngôi kể, sổ ngôi kể, shot list có `why`,
  prompt ảnh có character token, phụ đề, và số đo kiểm.
- Chặn 5 loại lỗi phổ biến **trước khi** bạn bỏ 3 giờ dựng: lạc ngôi kể, không có twist, nhân vật trôi, video tĩnh, tiếng sai chuẩn.
- Đo bằng Python thuần: số từ, thời lượng, số lần chuyển ngôi, % cảnh tĩnh, LUFS/true peak.

**Không làm:**
- Không sinh ảnh, không dựng phim, không thuê tài khoản AI giúp bạn.
- Không cam kết view. Không có con số "thuật toán" nào trong gói này được bịa ra.

---

## 6. Nếu bạn chỉ có điện thoại

Vẫn làm được, đúng thứ tự này:
1. Chat AI trên điện thoại → lấy `script.txt` + `shotlist.csv` (dán qua lại).
2. Sinh ảnh bằng app AI trên điện thoại (9:16), lưu theo số cảnh `s01`, `s02`…
3. Dựng + phụ đề bằng app dựng trên điện thoại (kéo ảnh theo shot list, thêm push/zoom nhẹ).
4. Đo tiếng: nếu không chạy được Python trên điện thoại, dùng **bảng kiểm tay** ở `05_TIENG.md` §4
   (app dựng thường có đồng hồ LUFS; nếu không có, giữ bed ở −12 dB và xuất WAV rồi nhờ máy tính đo một lần).

Chất lượng không giảm vì thiếu máy mạnh — chỉ chậm hơn.
