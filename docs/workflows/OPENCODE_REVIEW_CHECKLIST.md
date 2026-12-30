# Checklist Independent Review dành cho OpenCode

Dùng checklist này trong phiên Review riêng, không dùng kết luận của phiên Implement thay cho bằng chứng.

## A. Định danh PR

- [ ] Repository và PR đúng.
- [ ] PR mở, `draft=False`.
- [ ] Base/head branch và dependency chính xác.
- [ ] Ghi nhận head SHA.
- [ ] Commission/yêu cầu được Founder chấp thuận đã được đọc.

## B. Phạm vi và diff

- [ ] Đã đọc toàn bộ diff, không chỉ phần tóm tắt.
- [ ] Chỉ thay đổi file được phép.
- [ ] Không có thay đổi ngoài Commission.
- [ ] Không có artifact, file sinh tự động hoặc thay đổi không liên quan.
- [ ] Với stacked PR, diff chỉ thể hiện phần thuộc PR hiện tại.

## C. Nội dung localization

- [ ] Key/version/thứ tự được bảo toàn.
- [ ] Token scope, biến, thẻ định dạng, icon và ký tự điều khiển được bảo toàn.
- [ ] Không thiếu/thừa khóa.
- [ ] Nghĩa, chủ thể, hành động và sắc thái đúng source.
- [ ] Glossary/Approved terms được tuân thủ.
- [ ] Không tự dùng thuật ngữ Pending như chuẩn.
- [ ] Văn phong và trật tự câu tiếng Việt phù hợp.

## D. QA kỹ thuật

- [ ] Generator/coverage đạt.
- [ ] Token validation đạt.
- [ ] YAML/localization validation đạt.
- [ ] Header/BOM/encoding đúng.
- [ ] `check_loc` đạt.
- [ ] `qa_scan` đã kiểm tra; mọi cảnh báo được phân loại.
- [ ] Build mod đạt trên head SHA đã ghi nhận.
- [ ] QA chạy lại sau chỉnh sửa cuối cùng.

## E. Kết luận Review

- [ ] APPROVE — tất cả tiêu chí đạt.
- [ ] REQUEST_CHANGES — liệt kê lỗi, vị trí và hướng sửa.
- [ ] ESCALATE — nêu câu hỏi cần Founder/ChatGPT quyết định.

## F. Merge Gate (chỉ khi đã được ủy quyền Giai đoạn 3)

- [ ] Đúng head SHA đã Review/QA.
- [ ] Không còn thread hoặc yêu cầu thay đổi chưa xử lý.
- [ ] Không conflict; dependency cha đã Merge.
- [ ] Base branch và diff sau cập nhật đã được kiểm tra.
- [ ] Không có quyết định Founder đang chờ.
- [ ] Chính sách Merge cho phép OpenCode thực hiện ở giai đoạn hiện tại.
- [ ] Merge xong xác minh `merged=true` và ghi nhận SHA.

Nếu bất kỳ ô bắt buộc nào chưa đánh dấu được bằng bằng chứng, dừng. Không suy đoán để hoàn thành checklist.
