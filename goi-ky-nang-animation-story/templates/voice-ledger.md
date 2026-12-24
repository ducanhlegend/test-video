# SỔ GIỌNG KỂ — phần A (ngôi kể) + phần B (lần thu) + phần C (ghi sổ cuối)

> Hai thứ khác nhau, đừng trộn: **phần A** là *ai kể, biết gì, ở giây nào*; **phần B** là *lần thu giọng thật*.
> Phần A điền ở chặng 4 (trước khi viết script). Phần B điền ở chặng 7 (sau khi thu).

---

# PHẦN A — Sổ ngôi kể (điền TRƯỚC khi viết script)

| Đoạn | Giây | Ngôi | Người kể **biết** gì | Người kể **không** biết gì | Đại từ | Cầu nối vào đoạn (câu · cắt · tiếng) |
|---|---|---|---|---|---|---|
| 1 | 0–33 | `C` toàn tri | mọi thứ về căn nhà, kể cả chuyện Linh chưa biết | — (được phép biết trước **một lần**) | "Linh", "bà Tư", "nó" | mở đầu — không cần cầu nối |
| 2 | 33–60 | `A` ngôi 1 | chỉ những gì Linh thấy/nghe trong gương | không biết người trong gương là ai, không biết vì sao | "tôi" | câu: "Đêm thứ ba, tôi tự gỡ." · cắt cứng WS→CU · whoosh 0.2 s + lặng 0.3 s |

**Ba câu hỏi phải trả lời cho mỗi dòng:**
1. Ở ngôi này, người kể **có được** biết điều gì mà nhân vật không biết? (nếu không có → đổi sang ngôi 1 hoặc 3 giới hạn)
2. Đại từ nào? **Một** đại từ cho một nhân vật trong cả đoạn.
3. Cầu nối có đủ **3 phần** (câu chủ thể mới · cú cắt · tiếng) chưa?

**Kiểm sau khi điền:** `python3 ../tools/script_stats.py <script>.txt` — `switches` phải ≤ 2 và `mode chain` phải khớp cột "Ngôi" ở trên.

---

# PHẦN B — Sổ lần thu (điền SAU khi thu, không điền sau)

| Ngày | Video | Giọng (ai / thiết bị) | Nhịp (từ/giây) | Cao độ nền | Micro / khoảng cách | File gốc | Ghi chú |
|---|---|---|---|---|---|---|---|
| 2026-12-22 | Đừng gỡ khăn | giọng tôi (điện thoại) | 2.7 | giọng thật | điện thoại, 20 cm, phòng ngủ | `audio/take1.wav` | thu 1 lần, không cắt câu |
|  |  |  |  |  |  |  |  |

**Quy ước ghi:**
- **Giọng:** ghi *nguồn* — "giọng tôi", "TTS: <tên giọng>". Không ghi "giọng nữ".
- **Nhịp:** từ/giây, lấy từ `script_stats.py` (số từ ÷ độ dài thật của file WAV), không lấy từ cảm giác.
- **Cao độ nền:** "giọng thật" hoặc "+2 semitone" — nếu đã chỉnh thì ghi rõ đã chỉnh.
- **File gốc:** luôn là **WAV**. Đây là bản duy nhất được phép dựng lại từ đó.

**Ba luật:**
1. **Một giọng cho một series.** Đổi giọng giữa series thì phải nói với người xem.
2. **Ghi trước khi dựng.** Trí nhớ "hôm đó đọc nhanh hay chậm" sai trong vòng 2 ngày.
3. **Chuyển ngôi không tạo dòng mới** trong phần B — cùng một lần thu là cùng một dòng.

---

# PHẦN C — Ghi sổ cuối video (3 dòng, bắt buộc)

Điền sau khi xuất bản, để lần sau không lặp lại chính mình:

```
Twist là gì : người trong gương đội khăn của bà và đang cười
Cái giá     : chiếc khăn rằn
Câu kết     : "Từ hôm đó, mọi gương trong nhà tôi đều phủ khăn."
```

Trước khi viết truyện mới: **đọc 3 dòng của các tập trước** — nếu twist mới cùng loại (gương/ảnh phản chiếu,
"người thân đã mất vẫn ở đó"), đổi twist.

---

# Bàn giao cho người khác (nếu có)

Họ cần đúng 6 thứ — kiểm trước khi đưa:

- [ ] File WAV gốc của **toàn bộ** lời kể (không cắt)
- [ ] `script.txt` có marker ngôi
- [ ] Phần A của sổ này (giây · ngôi · cầu nối)
- [ ] Nhịp đọc đã dùng (từ/giây)
- [ ] Tên/đặc điểm giọng + thiết bị thu
- [ ] Mức đã trộn: bed bao nhiêu dB dưới lời, SFX ở mức nào

Thiếu một trong sáu → người dựng sau sẽ làm ra bản nghe khác hẳn.
