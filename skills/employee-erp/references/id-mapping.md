# Đổi ID tham chiếu sang tên

Dùng khi kết quả có ID cơ sở, thương hiệu, nhân viên… cần hiển thị kèm tên. Chỉ tra tên, không lấy thêm thông tin khác của đối tượng. Tra bằng tool danh mục tương ứng (lọc theo ID), chọn theo mô tả tool.

## Field → danh mục

| Field | Danh mục | Field tên |
|---|---|---|
| `branch_id`, `rel_branch_id`, `study_branch_id`, `primary_branch_id`, `params.branch_id` | Cơ sở | `name` |
| `brand_id`, `og_brand_id` | Thương hiệu | `name` |
| `city_id`, `city_code` | Tỉnh/thành | `name` |
| `ward_id` | Phường/xã | `name` |
| `department_id`, `rel_department_id` | Phòng ban | `name` |
| `position_id` | Vị trí | `name` |
| `job_title_id` | Chức danh | `name` |
| `shift_id` | Ca làm | `name` |
| `employee_id`, `assigned_employee_id`, `sale_id`, `manager_id`, `assigned_current_id`; `created_by` của cơ hội, hóa đơn | Nhân viên | `fullname` (chỉ lấy tên) |

Dễ nhầm:

- Không phải field `*_id` nào cũng là nhân viên. `_id` là mã của chính bản ghi.
- Ticket Call Center: `created_by` chỉ là nhân viên khi `created_type = employee`; nếu là `contact` thì là khách hàng, không tra danh mục nhân viên.
- `fullname` của khách hàng trên cơ hội không phải tên nhân viên phụ trách.
- `company_id`, `contact_id`, `partner_id` và field khác không có trong bảng: giữ ID, không đoán nguồn.

## Cách làm

1. Lấy dữ liệu chính trước. Chỉ đổi tên cho các dòng sẽ hiển thị (tối đa 10).
2. Dùng lại tên nếu kết quả đã trả kèm.
3. Gom ID cần tra theo loại, bỏ trùng và rỗng; truyền cả mảng ID trong một lần gọi nếu tool hỗ trợ. Mỗi ID chỉ tra một lần trong câu trả lời.
4. Không tra được (lỗi, thiếu quyền, không có tool): vẫn hiển thị bản ghi, ghi `ID 15 (chưa lấy được tên)`. Không đoán tên, không ẩn dòng.
5. Không kéo thêm quan hệ: tra tên nhân viên không kéo lương, hồ sơ, email, điện thoại.

Hiển thị dạng `Cơ sở Cầu Giấy (ID 15)` hoặc hai cột mã/tên, giữ đúng vai trò (người tạo, quản lý, phụ trách).

## Khi người dùng đưa tên

- Giữ nguyên cụm tên người dùng nói khi lọc.
- Không có kết quả: tra lại tối đa một lần theo rule tra danh mục trong `../SKILL.md` (mục Chọn tool và truy vấn), rồi hỏi lại.
- Nhiều kết quả: liệt kê tối đa 5 và hỏi chọn một lần, chưa gọi tool đích trong lượt đó.
- Tên người khác để tra dữ liệu cá nhân của họ: từ chối theo mục Phạm vi dữ liệu trong `../SKILL.md`.
