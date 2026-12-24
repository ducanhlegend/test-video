# LUẬT 0 — KHÔNG CÀI GÌ LÊN MÁY BẠN

> Ổ C:/ và D:/ gần đầy. Vì vậy luật số 0 của gói này: **không cài, không tải, không sinh file lớn** trên máy người dùng.
> Chỉ ba việc được phép: **đọc**, **tính**, **ghi tệp văn bản nhỏ**.

---

## 1. Gói này cần gì để chạy?

| Thứ | Có sẵn trên Windows/macOS/Linux? | Nếu không có |
|---|---|---|
| Python 3.8+ (để chạy `tools/*.py`) | thường **có** (macOS/Linux); Windows có thể chưa | dùng **bảng kiểm tay** ở `06_CONG-KIEM.md` và `05_TIENG.md` §4 — gói vẫn dùng được, chỉ mất phần đo tự động |
| Bất cứ thứ gì khác | — | **không cần gì cả** |

Toàn bộ `tools/` chỉ dùng thư viện chuẩn của Python: `sys, os, re, json, csv, math, wave, struct, tempfile`.
Không `pip install`. Không `npm install`. Không tải model. Không có `node_modules`.

**Kích thước thật của gói:** dưới 300 KB (toàn bộ là tệp văn bản + 4 tệp Python).

---

## 2. Những thứ người ta hay bảo bạn cài — và gói này làm gì thay thế

| Người ta bảo cài | Dung lượng điển hình | Gói này thay bằng |
|---|---|---|
| Node.js + thư viện dựng phim (Remotion…) | ~1 GB (kèm Chromium) | ảnh tĩnh + 2.5D trong app dựng có sẵn (`ANIMATION-HAY-STUDIO.md` §3) |
| ffmpeg | 100–300 MB | `tools/loudness.py` đọc WAV trực tiếp bằng Python; xuất WAV bằng app dựng |
| Model AI chạy local (Stable Diffusion…) | 4–20 GB | dùng công cụ AI trên web/app bạn đã có |
| Plugin/extension cho Studio, Premiere | 50–500 MB | không cần; mọi thứ ở đây là tệp văn bản |
| Font, template, sound pack | 100 MB–2 GB | dùng nhạc/tiếng có sẵn trong app dựng (kiểm bản quyền) |

---

## 3. Nếu bạn *thật sự* muốn cài một thứ gì đó

Không phải lúc nào cũng sai — nhưng phải **được bạn đồng ý trước**, với đủ 4 thông tin:

```
1. Tên + phiên bản:
2. Dung lượng tải về / sau khi cài (MB):
3. Cài vào đâu (đường dẫn tuyệt đối):
4. Cách gỡ (lệnh hoặc đường dẫn uninstall) + thư mục còn lại sau khi gỡ:
```

Thiếu một dòng → **không cài**. Đây là quy tắc cho cả người lẫn AI.

**Câu hỏi kiểm tra trước khi đồng ý:** *"Nếu gỡ nó ra, video tôi đã làm có mất không?"*
Nếu có → đó không phải công cụ, đó là nơi lưu trữ; phải có phương án khác.

---

## 4. File lớn sẽ sinh ra trong lúc làm — biết trước để không đầy ổ

Một short 60 giây, đường A:

| Loại | Số lượng | Mỗi cái | Tổng |
|---|---|---|---|
| Ảnh cảnh (PNG 1080×1920) | 16–20 | 1.5–3 MB | **25–60 MB** |
| Ảnh nhân vật (gốc + 6 biểu cảm × 2 người) | ~14 | 1.5–3 MB | **20–40 MB** |
| WAV lời kể (48 kHz, 16-bit, mono) | 1 | ~5.5 MB/phút | **~6 MB** |
| WAV master (stereo) | 1 | ~11 MB/phút | **~11 MB** |
| Video xuất (H.264 1080×1920, 60 s) | 1 | 25–80 MB | **25–80 MB** |
| **Tổng một short** | | | **~90–200 MB** |

**Ba cách giữ ổ trống:**
1. Làm trong một thư mục dự án, xoá `assets/shots/` sau khi đã xuất MP4 (ảnh sinh lại được từ prompt).
2. Xuất video **một lần**, không xuất nháp liên tục — mỗi bản nháp là 25–80 MB.
3. Giữ **WAV gốc của lời kể** (6 MB) — đây là thứ duy nhất không tái tạo được. Mọi thứ khác đều sinh lại được.

---

## 5. Ba thứ tuyệt đối không làm

1. **Không cài "bộ codec/tool pack" từ nguồn lạ** để xuất video — app dựng có sẵn đã đủ.
2. **Không tải model AI về máy** khi đã có công cụ web — dung lượng lớn, máy yếu còn chậm hơn.
3. **Không để AI tự chạy lệnh cài đặt** trong lúc bạn không nhìn. Mọi lệnh ghi vào ổ đĩa phải được bạn duyệt trước.

---

## 6. Cách kiểm gói này có "sạch" không (30 giây)

```bash
# 1) không có thư mục phụ thuộc nào
find . -name node_modules -o -name "*.exe" -o -name "*.dll" -o -name "*.so"

# 2) mọi import đều là thư viện chuẩn
grep -h "^import \|^from " tools/*.py | sort -u

# 3) không có lệnh tải/cài trong tool
grep -rn "pip install\|npm install\|curl \|wget \|urllib\|requests" tools/ || echo "sach"
```

Nếu cả 3 lệnh trên cho kết quả như trên (rỗng, chỉ thư viện chuẩn, "sach") thì gói này không ghi gì lên máy bạn
ngoài các tệp văn bản bạn tự tạo.
