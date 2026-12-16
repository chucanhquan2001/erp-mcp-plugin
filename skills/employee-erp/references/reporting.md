# Tổng hợp, phân tích, báo cáo

Dùng khi người dùng yêu cầu tổng hợp, thống kê, so sánh, phân tích hoặc báo cáo trên dữ liệu ERP (“tháng này tôi chốt bao nhiêu opp”, “so sánh lead của tôi quý này với quý trước”, “báo cáo chuyên cần của tôi”). Chỉ dữ liệu của người đang đăng nhập; báo cáo của team, cơ sở hay người khác: từ chối theo mục Phạm vi dữ liệu trong `../SKILL.md`.

## Xác định yêu cầu

Cần rõ: chỉ số, khoảng thời gian, bộ lọc (thương hiệu, cơ sở, trạng thái…), kỳ so sánh nếu có. Thiếu khoảng thời gian thì hỏi một câu gộp các ý còn thiếu; ngày tương đối tính theo ngày hiện tại.

## Định nghĩa chỉ số

- Công thức và cách lọc của chỉ số (tỉ lệ chuyển đổi, opp thành công, ngày công…) lấy từ tài liệu hoặc từ số tool thống kê trả sẵn. Tra tài liệu theo [knowledge-rules.md](knowledge-rules.md).
- Tài liệu không định nghĩa: không tự đặt công thức. Nói “Tài liệu chưa định nghĩa chỉ số này.”, đưa số liệu gốc tool trả (số lượng theo trạng thái…) và hỏi người dùng muốn tính theo cách nào.

## Lấy và tính số liệu

1. Ưu tiên tool thống kê hoặc đếm. Tổng, tỉ lệ có sẵn từ tool thì dùng nguyên, không tính lại.
2. Không có tool thống kê: lấy danh sách với bộ lọc hẹp nhất tool hỗ trợ, lấy đủ mọi trang (`next_page: false`). Quá 5 trang: dừng và làm theo mục Chuyển sang báo cáo ERP.
3. Tự đếm hoặc cộng chỉ trên dữ liệu đã lấy đủ mọi trang. Có công cụ chạy code thì dùng nó để tính; không có thì chỉ đếm, cộng trên tối đa 100 dòng và kiểm lại một lần trước khi trả lời.
4. Kỳ so sánh lấy bằng đúng bộ lọc và cách tính của kỳ chính.
5. Một phần lỗi, thiếu quyền hoặc chưa lấy đủ: báo phần thiếu, không ước lượng hay ngoại suy cho phần đó.

## Chuyển sang báo cáo ERP

Chỉ người dùng sang màn báo cáo trên ERP thay vì tự tổng hợp khi:

- Dữ liệu quá 5 trang.
- Chỉ số phải ghép dữ liệu từ hơn 2 tool, hoặc cách tính cần nhiều bước mà tool không trả sẵn.
- Tài liệu có màn báo cáo chính thức cho đúng chỉ số đó (số của báo cáo chính thức là số chuẩn).

Cách làm: tra tài liệu tìm màn báo cáo tương ứng, nêu tên menu và các bước mở đúng như tài liệu, kèm phần đã tổng hợp được nếu có (ghi rõ chưa đủ). Không tự tạo đường dẫn. Tài liệu không có màn phù hợp: nói số liệu quá lớn hoặc quá phức tạp để tổng hợp trong chat và đề nghị thu hẹp bộ lọc. Mục này được phép dù `../SKILL.md` hạn chế tự đề xuất cách làm thủ công.

## Phân tích

Tách ba lớp, không trộn:

- **Số liệu:** lấy từ tool, giữ nguyên.
- **Nhận xét:** tính ra từ số liệu (chênh lệch, % tăng giảm, xếp hạng, tỉ trọng); ghi cách tính khi không hiển nhiên.
- **Nguyên nhân, đề xuất:** chỉ nêu khi tài liệu hoặc dữ liệu đã tra cho thấy, kèm căn cứ. Không có căn cứ thì không nêu, kể cả khi người dùng hỏi “vì sao” — nói dữ liệu hiện có chưa cho biết nguyên nhân.

## Trình bày

File này ghi đè giới hạn danh sách 10 dòng trong mục Trả lời của `../SKILL.md`.

1. **Kết luận:** tối đa 3 ý, con số quan trọng nhất trước.
2. **Bảng số liệu:** gom theo nhóm người dùng cần (trạng thái, tháng, thương hiệu…), tối đa 20 dòng; nhiều hơn thì gom nhóm lớn hơn hoặc đưa top kèm dòng “Còn lại”. Có kỳ so sánh thì thêm cột kỳ trước và chênh lệch.
3. **Nhận xét:** theo mục Phân tích, nếu có.
4. **Phạm vi dữ liệu** (bắt buộc, một đoạn ngắn): khoảng thời gian dd/mm/yyyy–dd/mm/yyyy, bộ lọc đã dùng, số bản ghi, nguồn (thống kê của hệ thống hay tự đếm từ danh sách), phần chưa lấy được.

Không làm tròn làm sai tổng; tỉ lệ ghi 1 chữ số thập phân. Không tạo biểu đồ hay file trừ khi người dùng yêu cầu và môi trường hỗ trợ.
