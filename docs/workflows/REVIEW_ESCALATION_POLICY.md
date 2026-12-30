# Chính sách chuyển cấp khi Review PR (EU5VH)

## Cấp 1 — Routine

Ví dụ:
- Lỗi kỹ thuật hoặc token rõ ràng trong phạm vi Commission.
- Sai khác định dạng có thể sửa mà không đổi nghĩa/thuật ngữ đã duyệt.
- QA False Positive đã có tiền lệ và có bằng chứng tương ứng.

Xử lý: OpenCode sửa trong phạm vi được phép, chạy lại QA và Independent Review. Trong giai đoạn thử nghiệm, không tự Merge.

## Cấp 2 — Exception

Ví dụ:
- Cảnh báo QA mới chưa có tiền lệ.
- Conflict, base branch sai hoặc stacked dependency phức tạp.
- Diff bất thường, file ngoài phạm vi hoặc kết quả công cụ không nhất quán.
- Không đủ căn cứ xác định lỗi là False Positive.

Xử lý: dừng Merge; lập báo cáo có bằng chứng và chuyển ChatGPT đánh giá. Chỉ tiếp tục khi có hướng xử lý rõ ràng.

## Cấp 3 — Founder Decision

Bắt buộc chuyển Founder khi:
- Thuật ngữ mới hoặc thuật ngữ Pending.
- Thay đổi Glossary, quyết định Approved hoặc nội dung dịch đã được Founder duyệt.
- Thay đổi ý nghĩa, diễn giải lịch sử hoặc chính sách localization.
- Mở rộng Commission/phạm vi file.
- Thay đổi kiến trúc, quy trình, quyền truy cập hoặc chính sách Merge.
- Có bất đồng giữa tiêu chuẩn, source và quyết định trước đó.

Xử lý: không tự quyết định, không tự cập nhật chuẩn và không Merge phần liên quan cho đến khi Founder quyết định.

## Nguyên tắc báo cáo

Mỗi lần chuyển cấp phải nêu:
1. PR, branch và head SHA.
2. Commission và phạm vi bị ảnh hưởng.
3. Bằng chứng cụ thể (diff, key, token, log hoặc kết quả kiểm tra).
4. Điều đã xác minh và điều chưa chắc chắn.
5. Các phương án xử lý cùng rủi ro.
6. Hành động bị tạm dừng.

Không chuyển cấp chỉ bằng một câu “có lỗi”; phải cung cấp đủ dữ liệu để ra quyết định.
