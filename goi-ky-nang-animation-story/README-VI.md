# GÓI KỸ NĂNG — VIDEO HOẠT HÌNH KỂ CHUYỆN (short YouTube, 9:16)

**Phiên bản:** 1.0 · **Ngày:** 2026-12-22 · **Ngôn ngữ:** tiếng Việt (kịch bản có thể Việt hoặc Anh)
**Dùng cho:** AI độc lập (Claude, ChatGPT, Gemini…) làm video **hoạt hình** kể chuyện dọc 9:16, dài 45–90 giây,
**trộn ngôi thứ nhất và ngôi thứ ba**, nhân vật do bạn chọn.

---

## 0. Trả lời ngay câu hỏi: có cần Roblox Studio không?

**Không. Và không nên dùng.** Studio là trình dựng game; video hoạt hình không phải game. Dùng Studio chỉ thêm
ràng buộc (asset, physics, FPS, quyền phiên) mà không thêm được gì cho một short 60 giây.

Nhưng **"chỉ dùng AI độc lập"** cũng chưa đúng — cần phân biệt 3 việc:

| Việc | Ai làm |
|---|---|
| Truyện, kịch bản, nhịp, ghi chú giọng kể, shot list, prompt ảnh | **AI, ngay trong chat** — không cần gì cả |
| **Sinh ảnh / video** (khung hình thật) | công cụ tạo ảnh/video bạn đang có (AI image, hoặc AI video) |
| **Dựng + tiếng + phụ đề** | ứng dụng có sẵn trên máy bạn (CapCut/Clipchamp/Canva/DaVinci…) |

Nên: **Studio không cần; nhưng "AI độc lập" không tự render được.** Gói này chia việc rõ: AI làm 80 % (phần khó,
phần quyết định video hay hay dở), bạn chỉ bấm tạo ảnh và dựng theo shot list.

Ba đường sản xuất (chi tiết: `docs/ANIMATION-HAY-STUDIO.md`):

| | Đường A — **Ảnh tĩnh + 2.5D** ★ khuyên dùng | Đường B — AI video | Đường C — dựng bằng code |
|---|---|---|---|
| Cần gì | công cụ tạo ảnh + app dựng | công cụ AI video (thường trả phí) | Node.js (~1 GB đĩa) |
| Nhân vật có nhất quán? | **Có**, vì bạn kiểm từng ảnh | Khó, dễ trôi mặt | Có (bạn vẽ bằng code) |
| Thời gian 1 short 60 s | 2–4 giờ | 1–3 giờ + tiền | 1–2 ngày |
| Rủi ro | ảnh đẹp nhưng "tĩnh" nếu không biết làm chuyển động | tốn tiền, khoá nhân vật kém | tốn công, cần biết code |

---

## 1. Gói này giải quyết đúng 3 việc khó nhất

1. **Trộn ngôi kể** mà người xem không bị lạc: 3 chế độ kể, 6 luật chuyển, bảng đại từ tiếng Việt
   → `references/02_GIONG-KE.md` (đây là trái tim của gói).
2. **Truyện 60 giây vẫn có twist** và câu kết gọi lại luật: 9 nhịp + luật gieo–gặt
   → `references/01_TRUYEN.md`.
3. **Nhân vật nhất quán** qua 20–40 ảnh do AI sinh: 7 ô thiết kế + "character token" dán y nguyên vào mọi prompt
   → `references/04_NHAN-VAT.md`.

---

## 2. Cấu trúc gói

| Tệp | Nội dung | Đọc khi |
|---|---|---|
| `SKILL.md` | **Bản mệnh lệnh cho AI**: vai trò, 10 luật cứng, quy trình 8 bước **có điểm dừng chờ bạn duyệt** | Luôn đọc đầu tiên |
| `references/00_MOT-TRANG.md` | Một trang: mọi con số + 10 luật + 5 lần kiểm | Tra nhanh |
| `references/01_TRUYEN.md` | 9 nhịp cho 45–90 s, luật 1 câu, twist 1 hình, gieo–gặt, độ dài theo giây | Bước 1–3 |
| `references/02_GIONG-KE.md` | **Ngôi 1 / ngôi 3 giới hạn / ngôi 3 toàn tri**, 6 luật chuyển, đại từ, sổ giọng kể | Bước 3–4 |
| `references/03_HINH-ANH.md` | Bố cục 9:16, cỡ cảnh, chuyển động 2.5D, 1 cú cắt mấy giây, lỗi hình | Bước 6 |
| `references/04_NHAN-VAT.md` | 7 ô thiết kế, character token, bảng biểu cảm, khoá style | Bước 5–6 |
| `references/05_TIENG.md` | Thu giọng/TTS, nhịp đọc, nhạc, 3–5 tiếng động, phụ đề, master −14 LUFS | Bước 7 |
| `references/06_CONG-KIEM.md` | 5 cổng kiểm có ngưỡng: truyện / giọng kể / hình / tiếng / xuất bản | Bước 2, 4, 6, 8 |
| `references/07_QUY-TRINH.md` | **Bản vận hành 9 chặng** (0→8): đầu vào, tệp ra, cổng kiểm, câu chốt, thời gian | Làm việc |
| `templates/` | `story.json`, `script-template.txt` (có marker `[A] [B] [C]`), `voice-ledger.md`, `shotlist.csv`, `character-bible.md`, `image-prompt-block.md` | Mỗi bước |
| `tools/script_stats.py` | Đếm từ/câu, **ước thời lượng**, **kiểm ngôi kể & số lần chuyển**, phát hiện trôi đại từ | Bước 4–5 |
| `tools/shotlist_check.py` | Kiểm shot list: đủ nhịp, đủ `why`, thời lượng, % cảnh có chuyển động, caption quá dài | Bước 6 |
| `tools/loudness.py` | Đo loudness (BS.1770) + true peak, master về **−14 LUFS / −1 dBTP** | Bước 7 |
| `tools/selftest.sh` | Kiểm máy bạn dùng được tool nào (không cài gì) | Lần đầu |
| `docs/ANIMATION-HAY-STUDIO.md` | Vì sao không dùng Studio, ba đường A/B/C, chọn công cụ theo ngân sách | Khi ai đó đề xuất Studio |
| `docs/KHONG-CAI-DAT.md` | LUẬT 0: không cài gì lên máy bạn (Node, Python, ffmpeg, model…) | Luôn |

---

## 3. Bắt đầu trong 10 phút

```bash
# 1) máy bạn dùng được gì (không cài gì)
bash tools/selftest.sh

# 2) thử bộ đếm trên kịch bản mẫu
python3 tools/script_stats.py templates/script-template.txt --seconds 60

# 3) thử kiểm shot list
python3 tools/shotlist_check.py templates/shotlist.csv --seconds 60
```

Rồi mở `SKILL.md`, dán vào chat mới cùng 3 câu ở §4 dưới đây.

---

## 4. Ba câu để dán vào chat mới (cùng với cả thư mục này)

```
Bạn là đạo diễn video hoạt hình kể chuyện cho YouTube Shorts (9:16, 45-90 giây).
Gói kỹ năng ở thư mục này. Đọc theo thứ tự: SKILL.md → references/00 → 02_GIONG-KE → 01_TRUYEN → 07_QUY-TRINH.

Luật cứng:
- Làm đúng 8 bước trong SKILL.md, DỪNG ở mọi điểm duyệt và chờ tôi trả lời.
- Truyện do tôi chốt; bạn đề xuất 3 phương án rồi để tôi chọn. Không tự đổi truyện của tôi.
- Ngôi kể trộn 1 và 3 theo 02_GIONG-KE: tối đa 2 lần chuyển trong 90 giây, mỗi lần có cầu nối.
- Không bịa số liệu đo. Nếu chưa đo, nói "chưa đo" và đề nghị cách đo.
- KHÔNG cài đặt gì lên máy tôi (Node, Python, ffmpeg, model, plugin). Ổ C:/D: gần đầy. Xem docs/KHONG-CAI-DAT.md.
- Không báo "xong" khi chưa qua 5 cổng kiểm trong 06_CONG-KIEM.md.
```

---

## 5. Gói này **không** làm gì

- Không tự sinh ảnh/video (không có model trong gói). Nó tạo ra *prompt + shot list đủ chính xác* để bạn sinh.
- Không dựng phim. Nó tạo ra *bản dựng giấy* (shot list + timing) để bạn dựng đúng thứ tự.
- Không cam kết về view/thuật toán. Nó chỉ cam kết: truyện chặt, ngôi kể không lạc, hình nhất quán, tiếng đúng chuẩn.

---

## 6. Ghi công & nguồn

- Phần **nhịp điệu, luật 1 câu, twist một hình, gieo–gặt, câu kết gọi lại** kế thừa từ hai gói phân tích
  `1.rar`/`2.rar` (đo trên short của các kênh Roblox) và gói `goi-ky-nang-roblox-story/`. Những phần đó là
  **cấu trúc kể chuyện**, dùng được cho mọi loại hình — nhưng **mọi con số nhịp đọc trong gói này là mặc định
  soạn ra cho hoạt hình**, gắn nhãn `[SOẠN]`, không phải số đo của kênh hoạt hình nào. Cách tự đo: `05_TIENG.md` §1.
- Phần **ngôi kể trộn, 2.5D, character token, phụ đề tiếng Việt**: viết cho gói này.
- Không có nội dung, nhân vật, câu thoại hay thiết kế nào lấy từ kênh khác. Xem `references/00_MOT-TRANG.md` §5.
