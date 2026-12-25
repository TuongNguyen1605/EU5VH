# EU5VH

Mod Việt hóa cho Europa Universalis V. Ghi đè ngôn ngữ English (`l_english`): chạy trò chơi bằng English.
Không tạo locale `l_vietnamese` ở giai đoạn này.

## Cấu trúc

| Thư mục | Vai trò | Sửa tay? |
|---|---|---|
| `source/` | Bản English gốc, chép từ `game/main_menu/localization/english/` | Chỉ thay khi game cập nhật |
| `translation/` | Chỉ chứa key đã dịch, cùng đường dẫn với `source/` | Có |
| `main_menu/localization/english/` | Đầu ra của script, ghi đè nguyên file | Không |
| `glossary/` | Thuật ngữ đã duyệt; build cảnh báo chỗ dùng lệch | Có |
| `.metadata/` | Khai báo mod | Có |

## Quy trình

1. Dịch trong `translation/` theo `AGENTS.md`.
2. Khi vào `main`, GitHub Actions chạy `tools/build.py` và commit đầu ra. Pull request được kiểm tra cú pháp.
3. Muốn kiểm tra trên máy: `python3 tools/build.py`.

Không thêm hay sửa file trong `main_menu/`. Script sẽ dừng nếu phát hiện, để khỏi xóa mất bản dịch.
Nếu đã lỡ ghi vào đó, chạy `python3 tools/absorb.py` để chuyển sang `translation/`.

Khi game cập nhật: thay `source/`, chạy build và rà các mục "English đã đổi" và "Key không còn trong nguồn".
Sau khi rà xong, chạy `python3 tools/build.py --update-lock` để chốt mốc mới.

## Cài đặt để thử

Chép `.metadata/` và `main_menu/` vào
`Documents/Paradox Interactive/Europa Universalis V/mod/eu5vh/`, rồi bật mod trong launcher.

## Chưa xác minh

- Đã chạy thử trên 1.4.10 (đủ DLC): hiện tiếng Việt, không lỗi font. Chưa kiểm `error.log` và chưa rà toàn bộ giao diện.
- `source/` chưa được đối chiếu với file của bản 1.4.10.
- `source/dlc/` được giả định khớp đường dẫn `english/dlc/` của game.
