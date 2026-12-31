# Tiêu chuẩn Review Pull Request (EU5VH)

## 1. Mục đích và phạm vi

Tài liệu này quy định cách ChatGPT thực hiện Independent Review đối với PR localization và các thay đổi tài liệu/quy trình trong EU5VH. Review phải dựa trên source, Commission, Glossary, chính sách dự án và diff thực tế; không dựa đơn thuần vào kết luận của lượt Implement.

## 2. Phân quyền

- Founder phê duyệt thuật ngữ, bản dịch, Commission, Glossary, kiến trúc và ngoại lệ chính sách.
- ChatGPT định hướng localization, thiết kế/duy trì tiêu chuẩn, thực hiện Independent Review và thực hiện Merge theo ủy quyền của Founder.
- OpenCode có thể thực hiện Implement và QA theo Commission; không còn là tác nhân được ủy quyền Merge.
- Claude không còn là tác nhân bắt buộc trong chu trình Review/Merge.

ChatGPT không được tự Approved thuật ngữ Pending, thay đổi nội dung Founder đã Approved ngoài Commission, hoặc tự mở rộng phạm vi công việc.

## 3. Điều kiện đầu vào

Chỉ bắt đầu Review khi:
1. PR đang mở và không còn ở trạng thái Draft.
2. Có Commission hợp lệ hoặc yêu cầu thay đổi tài liệu được Founder chấp thuận.
3. Base/head branch và dependency được xác định.
4. Diff có thể truy xuất và không chứa thay đổi ngoài phạm vi chưa được giải trình.
5. Source, Glossary và các quyết định Approved liên quan đã được kiểm tra.

Nếu thiếu điều kiện, dừng và báo cáo; không tự giả định PR đủ điều kiện.

## 4. Review nội dung localization

Kiểm tra toàn bộ khóa bị thay đổi:

- Key, version và thứ tự khóa được bảo toàn.
- Các token `[...]`, `$...$`, `#...#!`, `@...!`, `§`, `\\n`, `\\\"` và escape sequence được bảo toàn chính xác.
- YAML/localization hợp lệ; không mất, trùng hoặc thêm khóa ngoài phạm vi.
- Không bỏ sót, thêm ý, đảo nghĩa hoặc làm sai quan hệ chủ thể/hành động.
- Thuật ngữ tuân thủ Glossary và quyết định Founder Approved.
- Văn phong trang trọng, phù hợp bối cảnh lịch sử; biến được đặt tự nhiên trong câu tiếng Việt.
- Nội dung nhất quán với các nhóm đã dịch có liên quan.

Review không phải quyền viết lại tùy ý. Nếu phát hiện lỗi rõ ràng trong phạm vi Commission, có thể yêu cầu Implement sửa; sau đó phải Review/QA lại. Nếu cần đổi thuật ngữ Approved, ý nghĩa đã duyệt hoặc phạm vi Commission, phải dừng và chuyển Founder.

## 5. Review kỹ thuật

Xác minh:
- Generator tạo đúng tập khóa theo Commission.
- Không thiếu/thừa khóa so với source và phạm vi được giao.
- Không có token error, YAML error hoặc lỗi cú pháp localization.
- Header/BOM và định dạng file đúng yêu cầu dự án.
- `check_loc` đạt.
- `qa_scan` không có lỗi mới chưa xử lý.
- False Positive/cảnh báo kế thừa có bằng chứng, được ghi rõ và không che lấp lỗi thực.
- Build mod thành công trên commit được Review.
- Diff chỉ chứa file được phép; không có build artifact.
- Commit/head SHA được kiểm tra lại sau mọi chỉnh sửa.

Build thành công không thay thế Review nội dung.

## 6. Tính độc lập của Review

- Thực hiện Review trong lượt/phiên riêng với lượt Implement; không sử dụng kết luận của lượt Implement làm bằng chứng thay thế.
- Tự đọc Commission, source, Glossary, diff và kết quả kiểm tra.
- Không chấp nhận kết luận “đã QA” nếu chưa kiểm tra bằng chứng.
- Ghi nhận head SHA được Review; nếu head thay đổi sau Review, Review và QA liên quan phải chạy lại.
- Review phải thể hiện lập luận, phát hiện và bằng chứng có thể kiểm tra lại; không được tự cấp APPROVE nếu còn điểm chưa xác minh.
- Nếu có reviewer agent/model khác, có thể dùng làm lớp kiểm tra bổ sung; không thay thế tiêu chuẩn bắt buộc.

## 7. Kết quả Review

Chỉ có ba kết quả:
- **APPROVE**: tất cả tiêu chí đạt, không còn vấn đề cần xử lý.
- **REQUEST_CHANGES**: có lỗi xác định, có thể mô tả rõ cách sửa.
- **ESCALATE**: thiếu căn cứ hoặc cần quyết định của Founder.

Không dùng APPROVE để biểu thị “cơ bản ổn” hoặc bỏ qua lỗi chưa giải quyết.

## 8. Lịch sử sửa đổi

- 2026-12-31 — Draft revision: cập nhật vai trò ChatGPT làm Independent Reviewer và Merge Operator theo ủy quyền của Founder; giữ yêu cầu Review riêng biệt với lượt Implement và giữ nguyên tiêu chuẩn kỹ thuật.
