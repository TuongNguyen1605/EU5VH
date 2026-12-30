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

### Đại từ nhân vật (`[X.GetHerHis]`, `[X.GetSheHe]`, `[X.GetHerHim]`...)
- Đại từ dùng chung là "người ấy", không phân biệt giới tính, đặt tại các khóa `CHARACTER_*` trong `interfaces_l_english.yml`. (Giả định, chưa kiểm trong game: các hàm này lấy chữ từ những khóa đó.)
- Sở hữu theo dạng "danh từ + của + hàm": `gương mặt của [CHARACTER.GetHerHis]`, không viết `[CHARACTER.GetHerHis] gương mặt`.
- Khi đại từ lặp làm câu nặng nề, viết lại câu và lược bớt hàm, miễn vẫn rõ nghĩa. Cảnh báo `[...]` do việc này là chấp nhận được.
- Không tự thêm hàm đại từ không có trong câu nguồn; khi cần chỉ người, ưu tiên hàm tên (`GetShortNameWithNoTooltip`) hoặc danh từ.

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
`glossary/glossary.tsv` là nguồn duy nhất cho các thuật ngữ đã được phê duyệt. Đọc trước khi dịch, không dùng từ trong cột `avoid`.

### Rà soát thuật ngữ đa nghĩa – bắt buộc trước khi dịch
Áp dụng cho mỗi tệp hoặc nhóm tệp mới, đặc biệt với sự kiện, quyết định, nhiệm vụ và nội dung có nhiều sắc thái lịch sử, chính trị, quân sự, kinh tế hoặc ngoại giao.

1. **Trích xuất ứng viên:** đọc toàn bộ source trong phạm vi công việc; lập danh sách từ/cụm từ có khả năng mang nhiều nghĩa hoặc thay đổi sắc thái theo ngữ cảnh. Không chỉ dựa vào từ điển hay một lần xuất hiện.
2. **Đối chiếu glossary:** phân loại mỗi ứng viên thành (a) đã có quy tắc rõ, (b) đã có nhưng thiếu phân biệt ngữ cảnh, hoặc (c) thuật ngữ mới. Không tự ý thay đổi mục đã Approved.
3. **Phân tích ngữ cảnh:** ghi lại nghĩa trong game, chủ thể/hành động liên quan, sắc thái lịch sử-văn phong và ví dụ source tiêu biểu. Phân biệt thuật ngữ cơ chế game với cách dùng thông thường.
4. **Đề xuất:** nêu cách dịch chính, phương án thay thế, ưu/nhược điểm, nguy cơ nhập nhằng và quy tắc chọn theo ngữ cảnh. Một từ tiếng Anh có thể có nhiều cách dịch tiếng Việt được duyệt nếu chức năng khác nhau.
5. **Chờ phê duyệt:** các đề xuất mới hoặc thay đổi được đánh dấu Pending/Draft trong tài liệu rà soát hoặc nội dung PR; không coi chúng là chuẩn và không đưa vào glossary chính thức trước khi được người phụ trách chấp thuận.
6. **Ghi nhận Approved:** chỉ sau khi được chấp thuận mới cập nhật `glossary/glossary.tsv`. Giữ nguyên định dạng TSV ba cột hiện hành (`english`, `vietnamese`, `avoid`) để tương thích công cụ build. Không tự ý thêm cột.
7. **Áp dụng và kiểm tra:** trong khi dịch, dùng đúng nghĩa đã duyệt theo ngữ cảnh; trước PR, rà lại các lần xuất hiện của thuật ngữ trong tệp và kiểm tra các mục `avoid`. Nếu gặp cách dùng mới chưa được quy định, tạm đánh dấu Pending và xin quyết định thay vì đoán.
8. **Duy trì nhất quán:** khi một quyết định thay đổi, rà các tệp đã dịch có liên quan và đề xuất sửa đồng bộ trong PR riêng hoặc phạm vi được phê duyệt.

### Trạng thái quyết định
- **Draft:** phương án đang soạn, chưa trình duyệt.
- **Pending:** đã đưa ra để xem xét, chưa có hiệu lực.
- **Approved:** đã được chấp thuận; chỉ trạng thái này mới được ghi vào glossary chính thức.
- **Deprecated:** thuật ngữ/cách dịch từng được duyệt nhưng đã bị thay thế; phải ghi rõ phương án thay thế và rà soát nội dung cũ.

Quy trình chi tiết, mẫu bảng rà soát và quy tắc duy trì glossary nằm tại `glossary/README.md`.

## Quy trình làm việc
1. Xác định source và phạm vi tệp cần dịch.
2. Hoàn tất rà soát thuật ngữ đa nghĩa và xin chốt các mục Pending trước khi dịch nội dung.
3. Dịch trong `translation/` theo glossary đã Approved và các quy tắc tại tài liệu này.
4. Kiểm tra đủ/không thừa key, thứ tự key, token nhúng, cú pháp YAML, BOM/header và cách dùng thuật ngữ.
5. Không đẩy thẳng lên `main`: tạo nhánh, mở PR; chỉ Review/Merge theo `docs/workflows/PR_REVIEW_STANDARD.md` và `docs/workflows/PR_MERGE_POLICY.md`.

Nếu chạy được lệnh, kiểm tra bằng `python3 tools/build.py`, nhưng không commit thay đổi trong `main_menu/`.

## Phân công
- ChatGPT: `events/`, `decisions/`, `missions/`, `dlc/`.
- Claude: `game_concepts`, giao diện, công cụ.

### Phối hợp giữa các công cụ
- Mỗi đợt việc chỉ một công cụ sửa; công cụ kia chỉ rà soát và góp ý, không commit vào các tệp của đợt đó.
- Trước khi bắt đầu: cập nhật từ `main`, xem các PR đang mở, rồi mở PR nháp có tiêu đề ghi rõ công cụ và phạm vi, ví dụ `[Claude] traits: đại từ sở hữu`.
- Chủ repo có thể giao một đợt ngoài phạm vi phân công; tiêu đề PR vẫn ghi rõ.
- Trước khi commit và trước khi mở PR để duyệt: cập nhật lại từ `main`. Nếu công cụ khác đã sửa cùng chuỗi, giữ bản trên `main` và báo chủ repo.
