# EU5VH

Mod Việt hóa cho Europa Universalis V. Ghi đè ngôn ngữ English (`l_english`): chạy trò chơi bằng English.
Không tạo locale `l_vietnamese` ở giai đoạn này.

## Cấu trúc

| Thư mục | Vai trò | Sửa tay? |
|---|---|---|
| `source/` | Bản English gốc, chép từ `game/main_menu/localization/english/` | Chỉ thay khi game cập nhật |
| `translation/` | Chỉ chứa key đã dịch, cùng đường dẫn với `source/` | Có |
| `main_menu/localization/english/` | Đầu ra của script, ghi đè nguyên file | Không |
| `glossary/` | Thuật ngữ đã duyệt và hướng dẫn chuẩn hóa thuật ngữ | Có |
| `.metadata/` | Khai báo mod | Có |

## Quy trình

1. Xác định source và phạm vi dịch.
2. Rà soát thuật ngữ đa nghĩa theo `glossary/README.md`; chốt các mục Pending trước khi dịch.
3. Dịch trong `translation/` theo `AGENTS.md` và chỉ sử dụng thuật ngữ Approved trong `glossary/glossary.tsv`.
4. Kiểm tra key, token, cú pháp, BOM/header và tính nhất quán thuật ngữ.
5. Mở PR; thực hiện Independent Review và Merge theo các chính sách trong `docs/workflows/`. Build đạt là điều kiện cần, không thay thế Review.

Khi phát hiện nghĩa mới hoặc cách dịch chưa được quy định, tạm dừng quyết định thuật ngữ đó, lập đề xuất Pending và xin phê duyệt. Không tự ý sửa glossary đã duyệt.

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


## Review và Merge

Quy trình chuẩn dành cho OpenCode được quy định tại [`docs/workflows/`](docs/workflows/): tiêu chuẩn Review, checklist, chính sách Merge, chuyển cấp và mẫu báo cáo. OpenCode chỉ được tự Merge PR Routine sau khi Founder phê duyệt giai đoạn ủy quyền tương ứng; trong giai đoạn thử nghiệm chỉ Review, không Merge.
