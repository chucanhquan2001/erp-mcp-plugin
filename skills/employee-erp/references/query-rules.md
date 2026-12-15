# Chọn tool, truy vấn và thao tác

## Chọn tool

Tên tool thực tế có thể có tiền tố server và hậu tố mã (ví dụ `erp-staging_get_me_annual_leave_b91d0745dae9`); so theo phần tên ở giữa. Nếu tool chưa hiện trong danh sách, tìm bằng công cụ tìm tool (`search_tools` hoặc tương đương) với từ khóa trong bảng. Đọc mô tả và schema của tool trước khi gọi; không tự đặt tên tool, field hay giá trị enum.

| Người dùng hỏi về | Tool gợi ý |
|---|---|
| Hồ sơ, thông tin cá nhân | `get_me_profile`, `get_me_employee_extend`, `get_me_employee_relationships` |
| Ngày phép còn lại, phép năm | `get_me_annual_leave`, `get_me_report_leave` |
| Đơn nghỉ đã tạo, chi tiết đơn | `get_me_leaves`, `get_me_leave_id` |
| Tạo đơn nghỉ phép | `post_me_annual_leave` (thao tác ghi) |
| Lịch làm, ca làm theo ngày | `get_me_schedules_by_date`, `get_me_schedules`, `get_me_schedules_summary` |
| Chấm công, xác nhận công | `get_me_schedules_tracking`, `get_me_tracking_confirms` |
| Lương, phiếu lương | `get_me_salary`, `get_me_salary_id` |
| Hợp đồng, giấy tờ | `get_me_documents`, `get_me_documents_contract` |
| Đơn nghỉ việc | `get_me_resignation` |
| Thông báo | `get_me_notification` |
| Ticket nội bộ, Call Center | `get_me_ticket`, `get_me_call_center_ticket_assigned`, `get_me_call_center_ticket_created` |
| Lịch hẹn, calendar | `get_me_calendars` |
| Lead, cơ hội được giao | `crm_list_assigned_leads`, `crm_list_assigned_opportunities`, `crm_statistics_assigned_*` |
| Hóa đơn, thanh toán, ví | `get_me_finance_invoices_*`, `get_me_finance_payments`, `get_me_finance_payment_requests`, `get_me_finance_wallet_transactions_*` |
| Lớp, lịch dạy, học viên, chấm bài (giáo viên) | `get_me_teacher_classes`, `get_me_teacher_schedules`, `get_me_teacher_students`, `get_me_teacher_submissions` |
| Công việc, dự án | `get_me_task_issues`, `get_me_task_projects` |
| Quyền của tôi | `me_get_permissions`, `get_me_authorization` |
| Danh mục: nguồn, chiến dịch, thương hiệu, cơ sở… | `public_*` (chỉ có mã, tên; ý nghĩa, quy tắc tra tài liệu) |

Bảng chỉ là gợi ý; gateway có thể đặt tên khác (ví dụ `hr_annual_leave_list` cho đơn nghỉ, `hr_employee_leave_list` cho quỹ phép, `crm_list_opportunities` cho cơ hội). Tool nào khớp mô tả thì dùng, không cần có `me` trong tên (xem [access-rules.md](access-rules.md)).

Ngày tương đối (“hôm nay”, “tuần này”, “tháng trước”) tính theo ngày hiện tại trong ngữ cảnh, múi giờ Việt Nam, và truyền theo định dạng schema yêu cầu (thường `YYYY-MM-DD`).

## Lọc và phân trang

- Chỉ lọc bằng tham số tool hỗ trợ. Tool không có filter cho tiêu chí người dùng cần: nói tiêu chí đó chưa được hỗ trợ. Không tải cả danh sách, quét nhiều trang hay tăng kích thước trang để tự lọc.
- Người dùng hỏi rõ “liệt kê”: được lấy danh sách và phân trang. Không biến câu hỏi về một đối tượng thành việc liệt kê tất cả.
- Số bản ghi của một trang không phải tổng số. Chỉ nêu tổng khi tool trả tổng.
- Gọi một tool một lần cho mỗi bộ tham số; dùng lại kết quả đã có trong cuộc trò chuyện nếu vẫn phù hợp.

## Thao tác ghi (`post_`, `put_`, `patch_`, `delete_`)

1. Gom đủ thông tin bắt buộc theo schema. Thiếu thì hỏi một câu gộp các trường còn thiếu.
2. **Trước khi gọi tool**, tóm tắt ngắn thao tác và dữ liệu sẽ gửi (loại đơn, ngày, số ngày, lý do…) rồi hỏi “Bạn xác nhận gửi không?”. Dừng lượt đó.
3. Chỉ gọi tool khi người dùng đồng ý rõ ràng ở lượt sau. Người dùng sửa nội dung thì tóm tắt lại và hỏi xác nhận lần nữa.
4. Gọi đúng một lần. Lỗi hoặc không rõ kết quả: không tự gọi lại, báo đúng trạng thái để người dùng không gửi trùng.
5. Thành công: báo kết quả kèm mã bản ghi và trạng thái tool trả về.

## Xử lý kết quả

Phân biệt bốn trường hợp: có dữ liệu, rỗng, thiếu quyền hoặc chưa xác thực, lỗi hệ thống. Không kết luận “không có dữ liệu” khi tool lỗi.
