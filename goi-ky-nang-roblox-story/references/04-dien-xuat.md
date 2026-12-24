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
