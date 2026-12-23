# DANH MỤC ÂM THANH (manifest) —— file KHÔNG chép vào gói, để tránh trùng 12 MB

> Hai bộ âm thanh dưới đây nằm trong `1.rar` ở thư mục cha. Gói hợp nhất giữ **danh mục + SHA-256 + giấy tờ nguồn**,
> không nhân bản 12 MB file (đúng yêu cầu "bỏ bớt cái giống hệt nhau"). **Giấy tờ thì đã có ở đây** — nên nếu sau này
> bạn xoá `1.rar`, phần pháp lý/nguồn gốc vẫn còn.

## Giấy tờ nguồn (đã cứu khỏi `1.rar`, không phải mở RAR nữa)

| Tệp | Nội dung |
|---|---|
| `credits-10-tieng-CC0.json` | từng tiếng CC0: tên gốc, tác giả, giấy phép, trang nguồn (freesound), cách kiểm bằng phép đo |
| `credits-18-tieng-dau-cau.json` | giấy tờ 18 tiếng "dấu câu" (pop, whoosh, riser…) |
| `usage-18-tieng-dau-cau.md` | hướng dẫn của tác giả: tiếng nào dùng vào đâu |
| `wanted-18-tieng-dau-cau.json` | danh sách truy vấn để tải lại / thay thế từng tiếng |

## Cách lấy ra khi cần
```bash
# trong thư mục cha (nơi có 1.rar): giải nén 1.rar, rồi chép vào code/public/<id>/ hoặc sfx/
# 1) bộ 18 tiếng "dấu câu" của tác giả gói cũ (pops, whooshes, risers…)
#    đường dẫn trong 1.rar: blocky-3d-story-video/blocky-3d-story-video.skill → template/sfx/*.wav
# 2) bộ 10 tiếng thế giới (CC0) + credits:
#    đường dẫn trong 1.rar: blocky-3d-story-video/extra-sounds/*.wav  (+ credits.json)
```

## A. 18 tiếng "dấu câu" (đóng gói trong .skill cũ) — 18 tệp, 2.29 MB
| tệp | bytes | sha256 (12) |
|---|---|---|
| `bell_pop.wav` | 82,604 | `4f2422361d29` |
| `camera_shutter.wav` | 61,484 | `540eddfd78b4` |
| `click.wav` | 18,284 | `de07360e02c8` |
| `clock_tick.wav` | 286,124 | `d2d1e29ffede` |
| `loading_anim.wav` | 365,804 | `f54f980485c9` |
| `loading_soft.wav` | 99,404 | `1723685547ac` |
| `money.wav` | 79,724 | `3996a295c8b4` |
| `pop_b.wav` | 73,004 | `6f2fae378eec` |
| `pop_c.wav` | 21,644 | `0078f75a12ef` |
| `pop_soft.wav` | 11,564 | `f4d93e577afb` |
| `pop_soft_in.wav` | 15,884 | `ce3d53479426` |
| `riser.wav` | 176,684 | `adcdb87461e9` |
| `riser_burst.wav` | 221,324 | `973deb370a4d` |
| `riser_fear.wav` | 686,444 | `1ec5978b8f3e` |
| `transition.wav` | 73,964 | `4bdb654e087e` |
| `whoosh_air.wav` | 93,164 | `2c3309a4f03c` |
| `whoosh_quick.wav` | 21,644 | `502dabe35d88` |
| `whoosh_short.wav` | 14,924 | `4a4992966ec7` |

## B. 10 tiếng thế giới, CC0 (trong `extra-sounds/`) — 10 tệp, 10.70 MB
Nguồn từng tiếng: xem `extra-sounds/credits.json` trong 1.rar.

| tệp | bytes | sha256 (12) |
|---|---|---|
| `crowd_cheer.wav` | 492,152 | `70d70962a227` |
| `crowd_panic.wav` | 1,126,372 | `ecf4edf305aa` |
| `drip.wav` | 45,410 | `87a87e165dd1` |
| `fire.wav` | 2,880,044 | `0fbd5fcac01a` |
| `hiss.wav` | 288,044 | `324789b2bf6a` |
| `pop.wav` | 48,044 | `5fe3c8c6f26e` |
| `rain_heavy.wav` | 2,880,044 | `08a997ae37c4` |
| `rain_light.wav` | 2,880,044 | `1dc73abde170` |
| `splash.wav` | 192,044 | `2c935fa148b4` |
| `thunder.wav` | 384,044 | `8a9659d6ed9a` |

## Ghi chú dùng tiếng (từ gói v3, R6 + 05)
- Giọng là vua. Bed nhạc thấp hơn giọng **10–15 dB**, không bao giờ tắt hẳn.
- Từ tượng thanh được **kể bằng lời** ("Knock. Knock. Knock.") đắt hơn là chèn file.
- Tránh tiếng gây khó chịu: chuông, tích tắc, bíp, hộp nhạc.
- Master khoảng **−14 LUFS**.
