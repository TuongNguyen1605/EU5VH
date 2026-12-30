# EU5VH — Quy trình vòng đời Pull Request

**Phiên bản:** 1.0  
**Trạng thái:** Approved  
**Phạm vi:** Quy trình vận hành PR cho bản địa hóa EU5VH  
**Nguồn thẩm quyền:** Quyết định phê duyệt của Founder  
**Lưu ý:** Tài liệu này quy định quy trình kiểm định; không cấp quyền tự động merge hoặc thay đổi Glossary.

## 1. Mục đích và nguyên tắc

Quy trình Gate-based PR Lifecycle bảo đảm mọi thay đổi được kiểm soát về phạm vi, thuật ngữ, chất lượng bản địa hóa, cấu trúc Git, Build và review.

Nguyên tắc bắt buộc:

1. Mọi PR phải đi qua các Gate áp dụng trước khi chuyển trạng thái.
2. Kết quả QA/Build phải gắn với đúng Head SHA.
3. Khi Head SHA thay đổi, kết quả QA và Build của SHA cũ hết hiệu lực.
4. `Ready for Review` chỉ cho phép bắt đầu review; không đồng nghĩa với Approved, Commission hoặc quyền merge.
5. Không tự động merge PR.
6. Glossary đã Approved là nguồn thuật ngữ chuẩn; không tự ý sửa.
7. Không được bỏ qua lỗi Critical. Mọi ngoại lệ hợp lệ phải được ghi bằng chứng và đúng thẩm quyền.

## 2. Trạng thái PR

| Trạng thái | Ý nghĩa |
|---|---|
| Draft | PR đang chuẩn bị hoặc chưa đủ điều kiện kiểm định |
| Pending | Đang chờ kiểm tra, quyết định hoặc xử lý dependency |
| Blocked | Có lỗi/điều kiện chưa đạt; không được tiến tiếp |
| Ready for Review | Đã đạt điều kiện để reviewer bắt đầu đánh giá |
| Approved | Nội dung được cấp có thẩm quyền chấp thuận |
| Commission | Có quyết định cho phép triển khai/tích hợp trong phạm vi cụ thể |
| Merged | Thay đổi đã được tích hợp vào nhánh đích |

Approved là quyết định về nội dung. Commission là sự cho phép triển khai trong phạm vi được duyệt. Hai trạng thái này không được suy ra từ Build Success hoặc Ready for Review.

## 3. Vòng đời và các Gate

Luồng chuẩn:

`Draft → G0 → G1 → G2 → G3 → G4 → G5 → Ready for Review → G6 → Approved/Commission → Merge`

PR có thể quay lại Gate tương ứng sau khi sửa lỗi. Việc sửa lỗi không tự động chứng minh Gate đã đạt; phải có kiểm định lại.

### G0 — Scope & Source Validation

**Mục tiêu:** Xác nhận nguồn gốc và phạm vi PR.

Kiểm tra:
- Task/nguồn nội dung xác định được.
- Danh sách tệp và key đúng phạm vi.
- Base branch và Head branch được xác định.
- PR cha và dependency được khai báo nếu là stacked PR.
- Không có thay đổi ngoài phạm vi.

**Pass:** Phạm vi và nguồn rõ ràng, không có thay đổi ngoài phạm vi.  
**Fail:** Thiếu nguồn, sai nhánh, thiếu dependency hoặc thay đổi vượt phạm vi.  
**Bằng chứng:** Task/source reference, danh sách tệp/key, branch và diff.

### G1 — Terminology Gate

**Mục tiêu:** Bảo đảm bản dịch tuân thủ Glossary.

| Trạng thái thuật ngữ | Quy tắc |
|---|---|
| Approved | Bắt buộc dùng đúng theo ngữ cảnh đã duyệt |
| Pending | Chưa được coi là chuẩn; phải xử lý trước khi ảnh hưởng nội dung |
| Draft | Chỉ là phương án đề xuất, không có hiệu lực |
| Chưa có trong Glossary | Có thể dùng tạm nếu không xung đột; ghi nhận nếu cần chuẩn hóa |

**Pass:** Không xung đột thuật ngữ Approved; các Pending ảnh hưởng nghĩa đã được giải quyết.  
**Fail:** Dùng sai thuật ngữ Approved hoặc trình bày Draft/Pending như chuẩn chính thức.  
**Bằng chứng:** Danh sách thuật ngữ đối chiếu và quyết định liên quan.

### G2 — Localization QA

**Mục tiêu:** Xác nhận chất lượng ngôn ngữ và toàn vẹn cú pháp Paradox.

Kiểm tra bắt buộc:
- Key và version không đổi.
- Scope `[...]` được bảo toàn từng ký tự.
- Biến `$...$` được bảo toàn cả định dạng.
- Thẻ `#...#!` cân bằng, đúng cấu trúc.
- Icon `@...!`, `\\n`, escape và ký tự điều khiển được bảo toàn.
- Không thêm/mất dấu ngoặc kép.
- Không có key trùng, key mất hoặc thay đổi ngoài phạm vi.
- BOM, encoding và header được bảo toàn.
- Nghĩa, ngữ cảnh lịch sử và văn phong phù hợp.

**Pass:** Tất cả kiểm tra bắt buộc đạt; không còn Critical/Major chưa xử lý.  
**Fail:** Có lỗi Critical hoặc Major chưa sửa.  
**Bằng chứng:** Checklist QA, diff, danh sách key và kết quả công cụ kiểm định.

### G3 — Branch & Diff Gate

**Mục tiêu:** Xác nhận cấu trúc nhánh và nội dung thay đổi hợp lệ.

Kiểm tra:
- Base branch đúng mục tiêu.
- Head branch đúng phạm vi.
- Diff không có thay đổi ngoài phạm vi.
- Không có conflict chưa giải quyết.
- Commit ancestry và stacked dependency xác định được.
- Rebase/force-push đã được đánh giá tác động.

**Pass:** Nhánh hợp lệ, diff đúng phạm vi, không conflict và dependency rõ.  
**Fail:** Sai base, thay đổi ngoài phạm vi, conflict hoặc dependency không thể xác minh.  
**Bằng chứng:** Base SHA, Head SHA, diff summary, mergeability và dependency.

### G4 — Build on Exact HEAD SHA

**Mục tiêu:** Chứng minh đúng phiên bản PR vượt qua Build.

Quy tắc:
- Build phải chạy trên Head SHA hiện tại.
- Ghi Workflow, Run ID, status và Tested SHA.
- Build Failure, In Progress hoặc thiếu bằng chứng không đạt.
- Tested SHA phải bằng Current Head SHA.
- Khi Head SHA thay đổi, phải chạy lại Build.

**Pass:** Workflow bắt buộc Success và Tested SHA = Current Head SHA.  
**Fail:** Build thất bại, chưa hoàn tất, thiếu bằng chứng hoặc chạy trên SHA cũ.

### G5 — Review Readiness Gate

**Mục tiêu:** Xác nhận PR đủ điều kiện đưa reviewer đánh giá.

Điều kiện:
- G0–G4 đều Pass trên phiên bản hiện tại.
- Không còn Critical hoặc Major.
- Không còn review comment/thread blocker chưa xử lý.
- Diff cuối cùng đã được kiểm tra.
- PR Readiness Report đầy đủ.
- Không có bằng chứng Stale.

**Pass:** Đủ bằng chứng và không còn blocker.  
**Kết quả:** Có thể chuyển sang Ready for Review. Trạng thái này không cho phép merge.

### G6 — Review & Commission

**Mục tiêu:** Xác nhận review và thẩm quyền tích hợp.

Kiểm tra:
- Reviewer đã đánh giá.
- Yêu cầu sửa đổi đã xử lý.
- Quyết định Founder đã có nếu thuộc thẩm quyền Founder.
- Commission xác định phạm vi cụ thể.
- Có bằng chứng phê duyệt.

Không tự động merge. Việc merge phải theo quyền được Founder ủy quyền và quyết định tích hợp hợp lệ.

## 4. Phân loại lỗi

| Mức | Định nghĩa | Quy tắc |
|---|---|---|
| Critical | Hỏng YAML, mất scope/biến/thẻ hệ thống hoặc làm hỏng cấu trúc | Chặn ngay; không waiver |
| Major | Sai nghĩa, sai thuật ngữ Approved, làm thay đổi nội dung lịch sử | Chặn Ready for Review |
| Minor | Diễn đạt thiếu tự nhiên hoặc chưa nhất quán nhưng không làm sai nghĩa | Yêu cầu sửa hoặc ghi nhận có kiểm soát |
| Suggestion | Cải thiện không bắt buộc, không ảnh hưởng nghĩa | Reviewer cân nhắc |

Không hạ severity chỉ để vượt Gate.

## 5. Glossary và Translation là hai luồng liên kết

**Glossary:** Discovery → Draft → Pending → Founder Approved → Commission → áp dụng.

**Translation:** Draft → G0 → G1 → G2 → G3 → G4 → G5 → Ready for Review → G6.

Một thuật ngữ Approved không đồng nghĩa PR cập nhật Glossary đã được Commission hoặc merged. PR dịch không được tự ý sửa Glossary đã Approved.

## 6. Stacked PR, dependency và SHA

Mỗi stacked PR phải ghi PR cha trực tiếp, nhánh nguồn/đích và các PR phụ thuộc.

Khi PR cha thay đổi:
1. Đánh giá tác động đến ancestry, diff và nội dung PR con.
2. Đánh dấu bằng chứng bị ảnh hưởng là STALE.
3. Kiểm tra lại dependency và diff.
4. Chạy lại QA/Build bị ảnh hưởng.
5. Chỉ tiếp tục khi bằng chứng mới hợp lệ.

Mỗi Readiness Report phải ghi:
- `base_sha`: commit nền.
- `head_sha`: commit hiện tại của PR.
- `tested_sha`: commit thực tế được kiểm định.

Với Build, điều kiện hợp lệ là `tested_sha == current_head_sha`. Nếu Head SHA của PR đổi, QA/Build gắn với SHA cũ hết hiệu lực. Không xóa lịch sử kiểm định.

## 7. PR Readiness Report và Issue Register

Mỗi PR duy trì **một báo cáo hiện hành**, đồng thời lưu lịch sử các lần kiểm định trước để truy xuất. Báo cáo ban đầu được đăng dưới dạng comment trong PR; sau đợt thí điểm, đánh giá lại việc chuyển sang artifact hoặc hình thức lưu trữ khác.

Với PR có rủi ro Major hoặc cao hơn, QA ngôn ngữ/nội dung phải có người kiểm định độc lập với người thực hiện PR. Với PR nhỏ, có thể kết hợp kiểm tra tự động và reviewer; kiểm tra tự động không thay thế phán quyết ngữ nghĩa.

Checklist được rà soát lại sau nhóm PR thí điểm đầu tiên, ghi nhận điểm thiếu, cảnh báo sai và phần gây trùng lặp trước khi đề xuất phiên bản tiếp theo.

Mỗi PR duy trì một báo cáo hiện hành, có lịch sử kiểm định. Báo cáo phải bao gồm:
- Định danh PR, URL, title, state, draft.
- Base/head branch, Base/Head SHA, danh sách file/key.
- Task/source và dependency.
- Kết quả Glossary.
- Kết quả QA G2.
- Diff, mergeability và dependency G3.
- Workflow, Run ID, Build status, Tested SHA.
- Review comments/threads và blockers.
- Kết quả G0–G6, trạng thái tổng thể và quyết định có thẩm quyền.

Mỗi issue phải có ID, file/key, severity, mô tả, hành động yêu cầu, bằng chứng, owner, status và người có thẩm quyền quyết định.

Kết quả Gate:
- PASS: đạt và có bằng chứng.
- FAIL: không đạt.
- PENDING: thiếu dữ liệu hoặc chờ quyết định.
- STALE: bằng chứng lỗi thời.
- N/A: không áp dụng, phải ghi lý do; không dùng để né kiểm tra bắt buộc.

Mẫu báo cáo và checklist chi tiết nằm tại:
- [PR Readiness Report](templates/PR_READINESS_REPORT.md)
- [Localization QA Checklist](templates/LOCALIZATION_QA_CHECKLIST.md)

## 8. Phân quyền

| Chủ thể | Trách nhiệm | Giới hạn |
|---|---|---|
| Founder | Phê duyệt Glossary, quyết định nội dung thuộc thẩm quyền, Commission và quyết định tích hợp theo ủy quyền | Không mặc định phải kiểm tra thủ công mọi lỗi kỹ thuật |
| Người thực hiện PR | Giữ đúng phạm vi, sửa lỗi, cung cấp nguồn và bằng chứng | Không tự xác nhận thay kiểm định độc lập |
| Reviewer | Đánh giá ngôn ngữ, ngữ cảnh, diff và blocker | Không tự thay đổi Glossary Approved |
| QA/Build automation | Kiểm tra kỹ thuật và tạo bằng chứng | Không phê duyệt ngữ nghĩa hoặc Commission |
| PR coordinator | Theo dõi Gate, dependency, report và trạng thái | Không tự vượt Gate hoặc merge |

Quyền chuyển Ready for Review thuộc PR coordinator sau khi xác minh G0–G5. Quyền merge thuộc Founder hoặc người được Founder ủy quyền rõ ràng.

## 9. Exception / Waiver

- Critical không được waiver.
- Major chỉ có thể được miễn trừ bằng quyết định rõ ràng của Founder, có lý do và bằng chứng.
- Minor có thể được chấp nhận có điều kiện nếu không sai nghĩa, không xung đột Glossary và được ghi nhận.
- Suggestion không bắt buộc sửa.
- Waiver phải ghi PR/phạm vi, lỗi, lý do, rủi ro, người duyệt và điều kiện/thời hạn hết hiệu lực nếu có.

Waiver chỉ áp dụng trong phạm vi được duyệt, không tạo tiền lệ tự động.

## 10. Tự động hóa

Có thể tự động thu thập metadata, SHA, Build, tổng hợp QA, phát hiện thay đổi ngoài phạm vi, dependency và tạo Readiness Report.

Không tự động:
- Phê duyệt thuật ngữ.
- Phán quyết ngữ nghĩa lịch sử.
- Waiver lỗi.
- Chuyển Approved/Commission.
- Merge PR.

Giai đoạn đầu automation chỉ báo cáo và đề xuất; không tự chuyển trạng thái.

## 11. Metrics và thí điểm

Theo dõi:
- First-pass QA rate.
- Build failure rate.
- Stale validation rate.
- Draft aging.
- Review rework rate.
- Glossary conflict rate.

Chưa đặt KPI trước khi có baseline.

Thí điểm:
1. Chạy song song bằng checklist/report, không đổi quyền hoặc workflow.
2. Đối chiếu lỗi lọt, cảnh báo sai, thời gian kiểm định và công việc trùng lặp.
3. Trình Founder đánh giá trước khi Commission triển khai rộng.

## 12. Quy tắc thay đổi tài liệu

Tài liệu này phản ánh quy trình v1.0 đã được Founder Approved. Mọi thay đổi nội dung quy trình phải qua PR riêng, ghi rõ lý do, tác động và phiên bản. Không tự ý sửa quy tắc vận hành trong PR dịch localization.

Việc tài liệu được merge không tự cấp quyền cho automation, không cho phép tự động merge PR và không thay thế Commission triển khai kỹ thuật.
