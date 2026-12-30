# EU5VH — PR Readiness Report

> Sao chép mẫu này vào báo cáo PR. Mỗi báo cáo phải gắn với một PR và Head SHA cụ thể. Không ghi PASS nếu thiếu bằng chứng.

## A. PR Identity

| Trường | Giá trị |
|---|---|
| PR Number / URL | |
| Title | |
| State / Draft | |
| Base Branch / Head Branch | |
| Base SHA | |
| Head SHA | |
| PR Parent / Related PRs | |
| Changed Files | |
| Changed Keys | |
| Task / Source Reference | |

## B. G0 — Scope & Source

| Kiểm tra | Kết quả | Bằng chứng / Ghi chú |
|---|---|---|
| Đúng phạm vi nhiệm vụ | PASS / FAIL / PENDING | |
| Đúng danh sách tệp | PASS / FAIL / PENDING | |
| Đúng nhóm key | PASS / FAIL / PENDING | |
| Nguồn nội dung xác định được | PASS / FAIL / PENDING | |
| Dependency khai báo đầy đủ | PASS / FAIL / N/A | |

**G0 Result:** PASS / FAIL / PENDING

## C. G1 — Terminology

| Key / Thuật ngữ | Glossary hiện hành | Bản dịch trong PR | Trạng thái | Kết luận / Bằng chứng |
|---|---|---|---|---|
| | | | Approved / Pending / Draft / New | |

**G1 Result:** PASS / FAIL / PENDING

## D. G2 — Localization QA

| Hạng mục | Kết quả | Số lỗi | Ghi chú |
|---|---|---:|---|
| Key & Version | PASS / FAIL | | |
| Scope Tokens | PASS / FAIL | | |
| Variables | PASS / FAIL | | |
| Formatting Tags | PASS / FAIL | | |
| Icons & Control Characters | PASS / FAIL | | |
| Quotes & Escaping | PASS / FAIL | | |
| Key Uniqueness & Ordering | PASS / FAIL | | |
| BOM / Encoding / Header | PASS / FAIL | | |
| Meaning & Historical Context | PASS / FAIL | | |
| Vietnamese Style | PASS / FAIL | | |

**G2 Result:** PASS / FAIL / PENDING

## E. G3 — Branch & Diff

| Kiểm tra | Kết quả | Bằng chứng |
|---|---|---|
| Base branch hợp lệ | PASS / FAIL | |
| Head branch hợp lệ | PASS / FAIL | |
| Diff đúng phạm vi | PASS / FAIL | |
| Không có conflict | PASS / FAIL | |
| Commit ancestry hợp lệ | PASS / FAIL | |
| Stacked dependency hợp lệ | PASS / FAIL / N/A | |
| Mergeable | true / false / unknown | |

**G3 Result:** PASS / FAIL / PENDING

## F. G4 — Build on Exact HEAD SHA

| Trường | Giá trị |
|---|---|
| Workflow | |
| Run ID / URL | |
| Workflow Status | Success / Failure / In Progress |
| Tested SHA | |
| Current Head SHA | |
| SHA Match | PASS / FAIL |
| Build URL | |

**G4 Result:** PASS / FAIL / PENDING / STALE

## G. G5 — Review Readiness

| Kiểm tra | Kết quả |
|---|---|
| G0–G4 đều PASS | PASS / FAIL |
| Không còn Critical | PASS / FAIL |
| Không còn Major | PASS / FAIL |
| Review comments đã xử lý | PASS / FAIL |
| Review threads đã xử lý | PASS / FAIL |
| Diff cuối đã kiểm tra | PASS / FAIL |
| Bằng chứng còn hiệu lực | PASS / FAIL |

**G5 Result:** PASS / FAIL / PENDING / STALE

## H. G6 — Review & Commission

| Trường | Giá trị |
|---|---|
| Reviewer | |
| Review Decision | APPROVED / CHANGES REQUESTED / PENDING |
| Founder Decision | |
| Commission Scope | / N/A |
| Commission Evidence | / N/A |

**G6 Result:** PASS / FAIL / PENDING

## I. Issue Register

| ID | File / Key | Severity | Description | Required Action | Evidence | Owner | Status |
|---|---|---|---|---|---|---|---|
| | | Critical / Major / Minor / Suggestion | | | | | Open / Fixed / Accepted / Rejected |

## J. Final Readiness

| Gate | Result |
|---|---|
| G0 | |
| G1 | |
| G2 | |
| G3 | |
| G4 | |
| G5 | |
| G6 | |

**Overall Status:** BLOCKED / PENDING / READY FOR REVIEW / APPROVED / COMMISSIONED / MERGED  
**Current Head SHA:**  
**Last Validation Time (UTC):**  
**Prepared By:**  
**Final Notes:**

### Quy tắc hiệu lực

- PASS phải có bằng chứng.
- N/A phải có lý do.
- Head SHA đổi: QA và Build của SHA cũ chuyển STALE.
- Base branch đổi: đánh giá lại G3 và các kiểm định bị ảnh hưởng.
- Glossary Approved thay đổi: đánh giá lại G1 ở các thuật ngữ liên quan.
- Review blocker mới: G5 chuyển FAIL hoặc PENDING.
- Không xóa lịch sử báo cáo; giữ lại các lần kiểm định trước.
