# Quy tắc cho mọi công cụ AI làm việc trong repo này

Việt hóa Europa Universalis V, ghi đè ngôn ngữ English.

## Được sửa
- `translation/`: cùng đường dẫn tương đối với `source/`.

## Không sửa, thêm hay xóa
- `main_menu/`: GitHub Actions tự sinh từ `source/` và `translation/`. File trong đó không "đặt sai chỗ".
- `source/`: chỉ thay khi game cập nhật.
- `tools/`, `.github/`: chỉ sửa khi chủ repo yêu cầu.

## Cách dịch
1. Đọc `glossary/glossary.tsv` và dùng đúng thuật ngữ.
2. File bắt đầu bằng `l_english:`, mã hóa UTF-8 BOM, mỗi dòng: ` key: "bản dịch"`.
3. Chỉ ghi key đã dịch và có trong file nguồn.
4. Giữ nguyên key, `[...]`, `$...$`, `#...#!`, `@...!`, `\n`.
5. Đọc file hiện có trước khi ghi. Không làm mất dòng đã dịch.
6. Văn phong trang trọng, cổ điển, hợp thời Cận đại. Không dịch từng chữ.

Nếu chạy được lệnh, kiểm tra bằng `python3 tools/build.py`, nhưng không commit thay đổi trong `main_menu/`.

## Phân công
- ChatGPT: `events/`, `decisions/`, `missions/`, `dlc/`.
- Claude: `game_concepts`, giao diện, công cụ.
