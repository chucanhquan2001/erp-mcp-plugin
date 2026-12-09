# Đổi ID tham chiếu sang tên

Dùng khi kết quả có ID cơ sở, thương hiệu, nhân viên… cần hiển thị kèm tên, hoặc khi người dùng đưa tên và cần tìm ID. Chỉ tra tên, không lấy thêm thông tin khác của đối tượng.

## Nguồn tên

| Field | Tool tra theo ID | Field tên |
|---|---|---|
| `branch_id`, `rel_branch_id`, `study_branch_id`, `primary_branch_id`, `params.branch_id` | `get_public_org_branches_id` | `name` |
| `brand_id`, `og_brand_id` | `get_public_org_brands_id` | `name` |
| `city_id`, `city_code` | `get_public_org_cities_id` | `name` |
| `ward_id` | `get_public_org_wards_id` | `name` |
| `department_id`, `rel_department_id` | `get_public_hr_departments_id` | `name` |
| `position_id` | `get_public_hr_positions_id` | `name` |
| `job_title_id` | `get_public_hr_job_titles_id` | `name` |
| `shift_id` | `get_public_hr_shifts_id` | `name` |
| `employee_id`, `assigned_employee_id`, `sale_id`, `manager_id`, `assigned_current_id`; `created_by` của cơ hội, hóa đơn | `get_public_hr_employees_id` | `fullname` (chỉ lấy tên) |

Lưu ý dễ nhầm:

- Không phải field `*_id` nào cũng là nhân viên. `_id` là mã của chính bản ghi.
- Ticket Call Center: `created_by` chỉ là nhân viên khi `created_type = employee`; nếu là `contact` thì là khách hàng, không tra HR.
- `fullname` của khách hàng trên cơ hội không phải tên nhân viên phụ trách.
- `company_id`, `contact_id`, `partner_id` và field khác không có trong bảng: giữ ID, không đoán nguồn.

## Cách làm

1. Lấy dữ liệu chính trước. Chỉ đổi tên cho các dòng sẽ hiển thị (tối đa 10).
2. Dùng lại tên nếu kết quả đã trả kèm.
3. Gom ID cần tra theo loại, bỏ trùng và bỏ giá trị rỗng. Mỗi ID chỉ tra một lần trong câu trả lời.
4. Không tra được (lỗi, thiếu quyền, không có tool): vẫn hiển thị bản ghi, ghi `ID 15 (chưa lấy được tên)`. Không đoán tên, không ẩn dòng.
5. Không kéo thêm quan hệ: tra tên nhân viên không kéo lương, hồ sơ, email, điện thoại.

Hiển thị dạng `Cơ sở Cầu Giấy (ID 15)` hoặc hai cột mã/tên, giữ đúng vai trò (người tạo, quản lý, phụ trách).

## Khi người dùng đưa tên

- Cơ sở, thương hiệu: tìm bằng `get_public_org_branches` / `get_public_org_brands` với filter tên nếu schema hỗ trợ. Giữ nguyên cụm tên người dùng nói.
- Nhiều kết quả: liệt kê tối đa 5 và hỏi chọn một lần, chưa gọi tool đích trong lượt đó.
- Không có filter theo tên: nói chưa tìm theo tên được, không tải cả danh sách để dò.
- Tên người khác để tra dữ liệu cá nhân của họ: từ chối theo [access-rules.md](access-rules.md).
