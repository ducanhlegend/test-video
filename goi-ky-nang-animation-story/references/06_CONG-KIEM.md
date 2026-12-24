# CỔNG KIỂM — CHẠY GÌ, ĐỌC GÌ, KHI NÀO DỪNG

> Máy kiểm không làm phim hay hơn. Nó chỉ **chặn ba thứ**: lỗi số học, lỗi nhất quán, lỗi "tự nói mình đã làm".
> Cả gói này có **5 cổng**; không qua cổng thì không đi tiếp.

---

## 1. Năm cổng

| # | Cổng | Tool / cách | Điều kiện qua |
|---|---|---|---|
| **G1** | Truyện | `tools/script_stats.py --check story` hoặc đọc tay | luật ≤ 12 từ, twist 1 hình, có cái giá, câu kết ≤ 14 từ |
| **G2** | Giọng kể | `tools/script_stats.py script.txt` | chuỗi ngôi hợp lệ, ≤ 2 lần chuyển, 0 câu "lai" |
| **G3** | Thời lượng | `tools/script_stats.py script.txt --seconds 60` | sai lệch ≤ ±10 % (54–66 s) |
| **G4** | Shot list | `tools/shotlist_check.py shotlist.csv` | đủ 9 nhịp, đủ `why`, ≤ 15 % static, caption ≤ 3 từ |
| **G5** | Tiếng | `tools/loudness.py final.wav` | −14 LUFS ±0.5, TP ≤ −1.0 dBTP |

Chạy tất cả một lần:

```bash
bash tools/selftest.sh          # kiểm chính các tool (chạy trước khi dùng)
bash tools/selftest.sh --full   # kiểm tool + chạy trên templates/ mẫu
```

---

## 2. Cách đọc đầu ra của `script_stats.py`

```
paragraphs      : 2
mode chain      : C -> A
switches        : 1  (gioi han: 2)
words           : 170
est. duration   : 63.0 s @ 2.7 tu/giay   (dich 60 s, lech +4.9%)
sentences       : 25  (dai nhat 12 tu, trung binh 6.8)
long sentences  : 0   (> 25 tu)
mixed sentences : 0   (cau o doan B/C co tu xung ngoi 1)
self pronouns   : tôi

KET QUA: DAT
```

> Tool in **không dấu** để không lỗi bảng mã trên console Windows. Nội dung vẫn đọc được; đừng "sửa" thành có dấu
> nếu bạn không chắc terminal của người dùng đọc được UTF-8.

| Dòng | Nghĩa | Ngưỡng |
|---|---|---|
| `mode chain` | chuỗi ngôi theo đoạn, đọc từ marker `[A]`/`[B]`/`[C]` | xem `02_GIONG-KE.md` §2 |
| `switches` | số lần đổi ngôi liền kề | ≤ 2 (mặc định) |
| `words` | số từ (tách theo khoảng trắng, bỏ dấu câu) | trong quỹ từ |
| `est. duration` | `words ÷ nhịp` | ±10 % đích |
| `long sentences` | câu > 25 từ | 0 |
| `self pronouns` | người kể tự xưng bằng mấy cách (chỉ tính "mình" khi đứng đầu câu, vì "mình" còn là đại từ phản thân) | 1 cách |
| `mixed sentences` | số câu nằm trong đoạn `[B]`/`[C]` mà có từ xưng ngôi 1 (rò rỉ ngôi kể) | `0` |

Tool so khớp đại từ **sau khi bỏ dấu**, nên script viết không dấu vẫn kiểm được.

**Khi tool báo lỗi, đừng sửa tool — sửa script.** Tool chỉ đếm; quyết định là của bạn (xem `02_GIONG-KE.md`).

---

## 3. Cách đọc đầu ra của `shotlist_check.py`

```
rows            : 16
beats covered   : 1,2,3,4,5,6,7,8,9   (du 9)
missing why     : none
static shots    : 2 / 16 = 12.5%      (gioi han 15%)
avg shot length : 3.75 s
total duration  : 60.0 s  (dich 60 s, lech +0.0%)
captions > 3w   : none
duplicate size  : none

KET QUA: DAT
```

| Dòng | Ngưỡng |
|---|---|
| `beats covered` | phải là **đủ 1..9**, không thiếu, không thừa nhịp lạ |
| `missing why` | `none` |
| `static shots` | ≤ 15 % |
| `avg shot length` | 2.5–4.0 s |
| `captions > 3w` | `none` |
| `duplicate size` | không có 2 dòng liền kề cùng cỡ + cùng hướng |

---

## 4. Kiểm đầu vào xấu (làm một lần cho mỗi tool mới)

Tool chạy đúng trên dữ liệu đẹp là chưa đủ. Phải thử:

| Thử | Kỳ vọng |
|---|---|
| Script 10 từ | báo "quá ngắn", **không** crash |
| Script không có marker | mặc định một ngôi, báo rõ đã đoán |
| Shot list trống / chỉ header | báo thiếu 9 nhịp, exit code 1 |
| CSV thiếu cột `why` | báo thiếu cột, exit code 1 |
| WAV im lặng / 0.1 s | báo lỗi rõ, **không** chia cho 0 |
| WAV không tồn tại | báo đường dẫn, exit 2 |
| File 24-bit / stereo | đọc được (stdlib `wave`) |

`tools/selftest.sh` đã bao gồm các ca này. Nếu bạn sửa tool, **chạy lại selftest trước khi báo xong**.

---

## 5. Báo cáo kiểm — mẫu câu

Khi bạn (AI) báo cho người dùng, dùng đúng dạng này, không nói "đã kiểm tra xong" chung chung:

```
G1 truyện   : ĐẠT — luật 9 từ, twist ở cảnh 13, cái giá = "cái khăn"
G2 giọng kể : ĐẠT — C → A → C, 2 lần chuyển, 0 câu lai
G3 thời lượng: ĐẠT — 168 từ ÷ 2.7 = 62.2 s (đích 60, +3.7 %)
G4 shot list: CHƯA — cảnh 7 và 8 cùng MS cùng hướng; cần đổi
G5 tiếng    : chưa có file (làm sau khi dựng)
```

Không bao giờ nói "ĐẠT" cho cổng chưa chạy. Không bao giờ nói "đã tối ưu" mà không có số.

---

## 6. Khi nào được bỏ qua cổng

Chỉ hai trường hợp, và phải nói rõ:
1. Người dùng **yêu cầu rõ** bỏ (ví dụ: "đừng kiểm tiếng, tôi tự trộn").
2. Video < 30 giây thử nghiệm → bỏ G4 (shot list), giữ G1–G3.

G5 **không** bỏ được nếu định đăng công khai: sai LUFS là lỗi người nghe cảm nhận được ngay.
