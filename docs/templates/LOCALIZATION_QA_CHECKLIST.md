# EU5VH — Localization & PR QA Checklist

> Checklist vận hành theo Gate G0–G6. Đánh dấu PASS chỉ khi đã kiểm tra và có thể cung cấp bằng chứng.

## G0 — Scope & Source Validation

- [ ] Task hoặc yêu cầu gốc xác định được.
- [ ] Danh sách tệp thay đổi đúng phạm vi.
- [ ] Danh sách key thay đổi đúng phạm vi.
- [ ] Không có nội dung ngoài nhiệm vụ.
- [ ] Nguồn nội dung có thể truy xuất.
- [ ] Base branch và Head branch chính xác.
- [ ] PR cha và PR phụ thuộc được khai báo nếu là stacked PR.

## G1 — Terminology Gate

- [ ] Đã đối chiếu Glossary hiện hành.
- [ ] Không vi phạm thuật ngữ Approved.
- [ ] Không tự biến Draft thành Approved.
- [ ] Thuật ngữ Pending có ảnh hưởng đến nghĩa đã được xử lý.
- [ ] Thuật ngữ mới cần chuẩn hóa đã được ghi nhận.
- [ ] Không tự sửa Glossary ngoài phạm vi Commission.
- [ ] Các mục `avoid` trong Glossary được tuân thủ.

## G2 — Localization QA

### Cấu trúc và token Paradox

- [ ] Key không bị dịch hoặc thay đổi.
- [ ] Version không bị thay đổi.
- [ ] Scope trong `[...]` được bảo toàn từng ký tự.
- [ ] Biến `$...$` được bảo toàn cả phần định dạng sau `|`.
- [ ] Thẻ `#...#!` đủ cặp, đúng cấu trúc.
- [ ] Giữ khoảng trắng sau mã thẻ mở.
- [ ] Icon `@...!` được bảo toàn.
- [ ] `\\n`, escape và ký tự điều khiển được bảo toàn.
- [ ] Không thêm hoặc làm mất dấu ngoặc kép.
- [ ] Không có key trùng hoặc key bị mất.
- [ ] Không thay đổi thứ tự ngoài phạm vi.
- [ ] BOM, encoding UTF-8 và header được bảo toàn.
- [ ] Mỗi chuỗi vẫn nằm trên một dòng và đóng ngoặc kép đầy đủ.

### Ngôn ngữ và nội dung

- [ ] Không sai lệch nghĩa so với source.
- [ ] Chủ thể, hành động, phủ định, điều kiện và quan hệ nhân quả được giữ đúng.
- [ ] Ngữ cảnh lịch sử, chính trị, quân sự, kinh tế hoặc ngoại giao được phản ánh chính xác.
- [ ] Văn phong trang trọng, phù hợp thời kỳ Cận đại.
- [ ] Câu tiếng Việt tự nhiên quanh các biến.
- [ ] Thuật ngữ nhất quán trong phạm vi tệp/nhóm tệp.

**G2 Pass condition:** Không có lỗi Critical hoặc Major chưa xử lý; toàn bộ kiểm tra cấu trúc bắt buộc đạt.

## G3 — Branch & Diff Gate

- [ ] Base branch đúng.
- [ ] Head branch đúng.
- [ ] Diff đã được xem xét.
- [ ] Không có file thay đổi ngoài phạm vi.
- [ ] Không có conflict chưa giải quyết.
- [ ] Commit ancestry được xác minh.
- [ ] Stacked dependency được xác minh.
- [ ] Rebase/force-push đã được đánh giá tác động.
- [ ] Không có thay đổi mới chưa được QA.

## G4 — Build on Exact HEAD SHA

- [ ] Workflow bắt buộc đúng.
- [ ] Run ID truy xuất được.
- [ ] Build hoàn tất Success.
- [ ] Tested SHA trùng Current Head SHA.
- [ ] Không có commit mới sau lần Build.
- [ ] Bằng chứng Build được ghi trong Readiness Report.

## G5 — Review Readiness

- [ ] G0–G4 đều PASS trên phiên bản hiện tại.
- [ ] Không còn lỗi Critical.
- [ ] Không còn lỗi Major.
- [ ] Review comments đã xử lý.
- [ ] Review threads đã xử lý.
- [ ] Diff cuối cùng đã được kiểm tra.
- [ ] PR Readiness Report đầy đủ.
- [ ] Không có bằng chứng STALE.

## G6 — Review & Commission

- [ ] Reviewer đã hoàn tất đánh giá.
- [ ] Yêu cầu chỉnh sửa đã được xử lý.
- [ ] Quyết định Founder đã được ghi nhận nếu cần.
- [ ] Commission có phạm vi cụ thể.
- [ ] Có bằng chứng phê duyệt.
- [ ] Điều kiện tích hợp đã được xác nhận.

## Severity reference

| Severity | Ví dụ | Quy tắc |
|---|---|---|
| Critical | Hỏng YAML, mất scope/biến/thẻ hệ thống | Chặn ngay; không waiver |
| Major | Sai nghĩa, sai thuật ngữ Approved | Chặn Ready for Review |
| Minor | Diễn đạt chưa tự nhiên nhưng không sai nghĩa | Sửa hoặc ghi nhận có kiểm soát |
| Suggestion | Cải thiện không bắt buộc | Reviewer cân nhắc |

## Invalidation rules

- Head SHA đổi: QA và Build của SHA cũ là STALE.
- Base branch đổi: đánh giá lại G3 và các kiểm định bị ảnh hưởng.
- Glossary Approved đổi: đánh giá lại G1 ở thuật ngữ liên quan.
- PR cha đổi: đánh giá dependency, diff và các kiểm định bị ảnh hưởng của PR con.
- Có review blocker mới: G5 chuyển FAIL hoặc PENDING.
- Không xóa lịch sử kiểm định cũ.
