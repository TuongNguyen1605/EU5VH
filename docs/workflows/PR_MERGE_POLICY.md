# Chính sách Merge Pull Request (EU5VH)

## 1. Nguyên tắc

Merge là hành động ghi thay đổi vào nhánh đích, không phải bước mặc định sau khi Build đạt. ChatGPT được Founder ủy quyền thực hiện Review và Merge PR theo chính sách này. Việc ủy quyền không miễn trừ bất kỳ Merge Gate nào.

## 2. Merge Gate bắt buộc

Trước mỗi lần Merge, xác minh lại trên trạng thái mới nhất:

1. PR đang mở, `draft=False`, đúng repository và đúng base/head.
2. Commission hoặc yêu cầu thay đổi đã được Founder chấp thuận.
3. Independent Review có kết quả APPROVE trên đúng head SHA hiện tại, được thực hiện trong lượt/phiên Review riêng, không dựa vào kết luận của lượt Implement hoặc bản tóm tắt của người thực hiện thay đổi.
4. Không còn review thread chưa giải quyết hoặc yêu cầu thay đổi chưa xử lý.
5. QA đầy đủ đạt trên commit mới nhất: generator, key coverage, token, YAML/localization, `check_loc`, `qa_scan` và Build mod.
6. Mọi cảnh báo/False Positive được ghi rõ, có căn cứ và đã được chấp nhận theo chính sách hiện hành; không còn lỗi mới chưa giải quyết.
7. Diff cuối cùng chỉ chứa phạm vi được phép; không có file ngoài Commission hoặc build artifact.
8. PR không có conflict và dependency đã được đáp ứng.
9. Không có yêu cầu Founder đang chờ xử lý.
10. Head SHA không thay đổi giữa lúc xác minh và lúc gửi yêu cầu Merge.

Nếu bất kỳ điều kiện nào không đạt hoặc không xác minh được, **NO MERGE**.

## 3. Stacked PR và dependency

- Merge theo thứ tự dependency; PR cha phải Merge trước PR con.
- Sau khi PR cha Merge, cập nhật base PR con về `main` theo chính sách nhánh của dự án.
- Kiểm tra lại diff để bảo đảm không mất, lặp hoặc kéo theo thay đổi ngoài phạm vi.
- Chạy lại QA/Build nếu base update làm thay đổi nội dung hoặc trạng thái kiểm tra.
- Independent Review phải được làm mới nếu head SHA thay đổi.
- Không Merge PR con chỉ vì PR cha đã Merge.

## 4. Phương thức Merge

- Dùng phương thức Merge phù hợp với chính sách repository và cấu trúc lịch sử commit của dự án.
- Không tự bật auto-merge hoặc thay đổi repository settings.
- Truyền expected head SHA nếu công cụ hỗ trợ để ngăn Merge một head đã thay đổi.
- Sau thao tác, xác minh GitHub trả về `merged=true`, ghi nhận merge commit SHA và cập nhật trạng thái PR liên quan.
- Nếu thao tác thất bại hoặc phản hồi không rõ, không lặp lại mù quáng; đọc trạng thái PR trước.

## 5. Phạm vi ủy quyền

- Founder ủy quyền cho ChatGPT thực hiện cả Independent Review và Merge đối với PR trong repository EU5VH, theo đúng quy trình và các Merge Gate của tài liệu này.
- OpenCode không còn là tác nhân được ủy quyền Merge theo ủy quyền hiện hành; không được tự Merge PR.
- ChatGPT không được tự Approved thuật ngữ Pending, thay đổi nội dung Founder đã Approved ngoài Commission, hoặc tự mở rộng phạm vi công việc.
- PR có thay đổi thuật ngữ/chính sách/kiến trúc, nội dung Founder Approved, Commission hoặc ngoại lệ cấp cao phải chuyển Founder; không thuộc diện Routine.
- Không áp dụng hồi tố quyền Merge cho PR đang mở chỉ dựa trên việc đã có review/QA cũ; từng PR phải được xác minh lại theo trạng thái và chính sách hiện hành.

## 6. Lịch sử sửa đổi

- 2026-12-31 — Draft revision: cập nhật phân quyền theo ủy quyền của Founder; ChatGPT đảm nhiệm Review và Merge; giữ nguyên toàn bộ Merge Gate, điều kiện exact-head, QA/Build, dependency và nguyên tắc NO MERGE. Chờ PR governance được kiểm tra và chấp thuận theo quy trình dự án.
