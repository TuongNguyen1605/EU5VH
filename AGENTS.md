# Quy tắc cho mọi công cụ AI làm việc trong repo này

Việt hóa Europa Universalis V, ghi đè ngôn ngữ English.

## Được sửa
- `translation/`: cùng đường dẫn tương đối với `source/`.

## Không sửa, thêm hay xóa
- `main_menu/`: GitHub Actions tự sinh từ `source/` và `translation/`. File trong đó không "đặt sai chỗ".
- `source/`: chỉ thay khi game cập nhật.
- `tools/`, `.github/`: chỉ sửa khi chủ repo yêu cầu.

## Vai trò
Chuyên gia bản địa hóa Europa Universalis V sang tiếng Việt.

## Cú pháp (bắt buộc)
1. File bắt đầu bằng `l_english:`, UTF-8 BOM. Mỗi dòng: ` key: "bản dịch"`.
2. Giữ nguyên key (và số phiên bản nếu có), `[...]`, `$...$` kể cả phần sau `|`, `@...!`, `§`, `\n`, `\"`.
3. Thẻ `#... #!` phải đủ cặp, giữ khoảng trắng sau mã mở.
4. Mỗi chuỗi nằm trên một dòng và đóng đủ `"`. Không xuống dòng thật.
5. Ngoặc kép bên trong chuỗi: `\"` hoặc `'...'`.
6. Chỉ ghi key có trong file nguồn. Đọc file trước khi ghi, không làm mất dòng đã dịch.

## Văn phong
- Trang trọng, cổ điển, hợp thời Cận đại. Không từ lóng, không dịch từng chữ.
- Xưng hô theo ngữ cảnh: Ta, Trẫm, Triều đình, Quốc gia. Tránh Tôi/Bạn, trừ hội thoại đời thường.
- Sắp xếp trật tự từ tự nhiên quanh biến.

### Xưng hô trong giao diện
- "we/our" của quốc gia người chơi: dùng "ta". Nhãn ngắn được lược đại từ nếu vẫn rõ nghĩa.
- "you" trong nút bấm, cài đặt, mod: lược đại từ.
- "your" do nước khác nói hoặc nói về người chơi: "ta"; lời đối thoại có thể dùng "ngài".
- Không dùng "chúng tôi", "bạn".
- Ngoại lệ, được giữ "chúng tôi", "tôi": người nói là nhà phát hành (điều khoản, thông báo pháp lý), câu trích dẫn, hoặc hội thoại cá nhân.
- "bạn" với nghĩa bằng hữu (bạn bè, "bạn hay thù") không phải đại từ xưng hô, được dùng.

## Tên riêng
- Tên nhân vật, dòng tộc và phần lớn địa danh: giữ tiếng Anh.
- Quốc gia và vùng lớn đã có tên Việt quen dùng: dùng tên Việt (Pháp, Anh, Ai Cập).

## Khuôn tên chỉ số (`modifier_types`)
| Tiếng Anh | Tiếng Việt |
|---|---|
| X Output / X Demand | Sản lượng X / Nhu cầu X |
| X Cost (Modifier) | Chi phí X |
| X Speed / X Efficiency | Tốc độ X / Hiệu suất X |
| X Impact | Mức ảnh hưởng của X |
| X Establishment Speed | Tốc độ vững vàng của X |
| Ban Exports / Imports of X | Cấm xuất khẩu / nhập khẩu X |
| Max Literacy for X | Tỉ lệ biết chữ tối đa của X |
| Allow X / Cannot X | Cho phép X / Không thể X |
| Monthly X | X hằng tháng |
| Progress to X | Tiến về X |
| Local X | X tại địa bàn |
| National X, Global X | X toàn quốc ("Global" là toàn quốc gia, không phải toàn thế giới) |

Mô tả: "This impacts" = Ảnh hưởng đến; "This modifies" = Điều chỉnh; "This determines" = Quyết định; "This allows us to" = Cho phép ta; "This blocks" = Ngăn; "How much / How quickly" = Mức độ / Tốc độ.

## Thuật ngữ
`glossary/glossary.tsv` là nguồn duy nhất. Đọc trước khi dịch, không dùng từ trong cột `avoid`.

## Quy trình
Không đẩy thẳng lên `main`: tạo nhánh, mở PR, chỉ merge khi "Build mod" đạt.

Nếu chạy được lệnh, kiểm tra bằng `python3 tools/build.py`, nhưng không commit thay đổi trong `main_menu/`.

## Phân công
- ChatGPT: `events/`, `decisions/`, `missions/`, `dlc/`.
- Claude: `game_concepts`, giao diện, công cụ.
