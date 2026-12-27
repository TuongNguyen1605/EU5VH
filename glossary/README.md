# Quy trình rà soát và phê duyệt thuật ngữ

Tài liệu này quy định cách phát hiện, phân tích, phê duyệt và duy trì thuật ngữ Việt hóa EU5. Đây là hướng dẫn quy trình; `glossary.tsv` vẫn là nguồn dữ liệu chuẩn duy nhất cho thuật ngữ đã được Approved.

## 1. Khi nào phải rà soát?

Thực hiện trước khi dịch mỗi tệp hoặc nhóm tệp mới. Ưu tiên rà các nội dung có mật độ thuật ngữ cao: sự kiện lịch sử, ngoại giao, chiến tranh, chính thể, kinh tế, tôn giáo, luật pháp và thiết chế xã hội. Khi phạm vi chỉ có vài key đơn giản, vẫn phải kiểm tra glossary hiện hành nhưng có thể ghi nhận rằng không phát sinh ứng viên mới.

## 2. Tiêu chí chọn thuật ngữ

Đưa vào danh sách rà soát nếu có ít nhất một đặc điểm:
- Có nhiều nghĩa từ vựng và bản dịch phụ thuộc câu.
- Có nghĩa phổ thông khác với nghĩa cơ chế trong EU5.
- Có sắc thái chính trị, pháp lý, quân sự, tôn giáo hoặc xã hội đặc thù thời kỳ Cận đại.
- Có thể là danh từ, động từ hoặc tính từ với cách dịch khác nhau.
- Thường xuất hiện trong nhiều hệ thống game và dễ bị dịch không nhất quán.
- Bản dịch hiện có trong glossary quá rộng, gây nhập nhằng hoặc có nguy cơ sai trong một ngữ cảnh cụ thể.

Không đưa mọi từ thông dụng vào danh sách chỉ vì chúng có nhiều nghĩa trong từ điển; phải có bằng chứng về ngữ cảnh thực tế trong source.

## 3. Các bước phân tích

Với mỗi thuật ngữ ứng viên:
1. Thu thập các câu/key source đại diện, không tách từ khỏi câu.
2. Xác định từ loại, chủ thể, đối tượng, hành động và hệ thống game liên quan.
3. Gom các lần xuất hiện có cùng nghĩa; tách nhóm khi chức năng hoặc sắc thái khác nhau.
4. Đối chiếu mục hiện hành trong glossary, bao gồm cột `avoid`.
5. Đề xuất bản dịch theo văn phong lịch sử – ngoại giao, đồng thời kiểm tra độ tự nhiên khi đặt cạnh biến và scope trong câu tiếng Việt.

## 4. Mẫu phiếu thuật ngữ

Dùng cấu trúc sau trong tài liệu rà soát hoặc phần thảo luận PR:

| Trường | Nội dung cần ghi |
|---|---|
| English term | Từ/cụm từ nguyên bản |
| Source context | Key và câu source tiêu biểu |
| Meaning in context | Nghĩa và chức năng trong game |
| Proposed Vietnamese | Phương án dịch đề xuất |
| Alternatives | Phương án khác nếu có |
| Distinction rule | Quy tắc phân biệt các nghĩa/ngữ cảnh |
| Risks | Nguy cơ nhập nhằng, sai sắc thái hoặc xung đột glossary |
| Status | Draft / Pending / Approved / Deprecated |
| Decision note | Người/PR phê duyệt, lý do và ngày quyết định |

Một thuật ngữ có thể có nhiều dòng đề xuất nếu có nhiều nghĩa. Phải mô tả điều kiện chọn từng cách dịch, không dùng một bản dịch chung khi điều đó làm mất nghĩa.

## 5. Phê duyệt và cập nhật dữ liệu

- Draft và Pending chỉ là đề xuất, không phải chuẩn dịch.
- Chỉ người phụ trách dự án hoặc người được ủy quyền mới chốt Approved.
- Sau khi Approved, cập nhật `glossary.tsv` theo đúng cấu trúc ba cột hiện hành: `english`, `vietnamese`, `avoid`.
- Không thêm cột, đổi tên cột hoặc thay định dạng TSV nếu chưa kiểm tra và cập nhật toàn bộ công cụ đọc glossary.
- Nếu cấu trúc TSV hiện tại không biểu đạt đủ sắc thái, lưu quy tắc chi tiết trong tài liệu rà soát/ghi chú PR; chỉ đưa bản dịch được chọn và các biến thể cần tránh vào TSV.
- Khi Deprecated, không âm thầm xóa lịch sử quyết định: ghi rõ cách dịch thay thế và phạm vi cần rà lại. Dữ liệu chuẩn trong TSV phải phản ánh phương án hiện hành.

## 6. Kiểm tra sau khi phê duyệt

Trước khi mở PR dịch:
- Tìm toàn bộ lần xuất hiện của thuật ngữ trong phạm vi dịch.
- Kiểm tra từng ngữ cảnh có tuân thủ quy tắc phân biệt đã duyệt hay không.
- Kiểm tra các cách dịch nằm trong cột `avoid`.
- Đảm bảo không biến một quyết định Pending thành cách dịch mặc định.
- Nếu source có nghĩa mới chưa được duyệt, ghi nhận Pending và không tự suy diễn thành quy tắc chung.

Khi một thuật ngữ được thay đổi sau này, xác định các tệp chịu ảnh hưởng và đề xuất cập nhật đồng bộ bằng PR có phạm vi rõ ràng.

## 7. Nguyên tắc cốt lõi

Ưu tiên đúng nghĩa trong ngữ cảnh hơn sự nhất quán máy móc. Nhất quán có nghĩa là cùng một nghĩa được dịch thống nhất; không có nghĩa là mọi nghĩa của một từ tiếng Anh đều phải dùng chung một từ tiếng Việt.
