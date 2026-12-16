# Chẩn đoán tình huống của chính người hỏi

Dùng khi người dùng hỏi vì sao việc **của chính họ** không như mong đợi: “đã duyệt mà vẫn…”, “sao tôi không…”, “tôi đã làm X nhưng Y”. Hỏi về tình huống của người khác: từ chối theo mục Phạm vi dữ liệu trong `../SKILL.md`.

## Các bước

1. **Tra tài liệu trước** theo [knowledge-rules.md](knowledge-rules.md), lấy danh sách nguyên nhân hoặc điều kiện (Rule hệ thống, mục “Khi kết quả không như mong đợi”, Require). Không tìm thấy tài liệu nêu nguyên nhân: trả lời “Mình chưa tìm thấy tài liệu hướng dẫn cho nội dung này.” và dừng, không tự đối chiếu.
2. **Xác định đối tượng** chỉ khi tài liệu chia theo đối tượng (văn phòng, tư vấn viên, giáo viên…): lấy hồ sơ của tôi, rồi chỉ dùng phần tài liệu đúng đối tượng; thiếu thì tra lại có ghép tên đối tượng.
3. **Lấy dữ liệu của tôi** chỉ cho những nguyên nhân tài liệu đã nêu, lọc đúng ngày hoặc bản ghi người dùng nói. Không quét toàn bộ dữ liệu, không gọi tool cho nguyên nhân tài liệu không nêu.
4. **Đối chiếu từng nguyên nhân** với dữ liệu: Khớp / Không khớp / Không kiểm tra được (tool không trả field cần thiết, lỗi, thiếu quyền). Không suy ra kết quả từ field không liên quan.
5. **Kết luận** chỉ trong phạm vi tài liệu và dữ liệu đã tra. Không dùng thao tác ghi để sửa lỗi trừ khi người dùng yêu cầu rõ.

## Trình bày

1. Một câu kết luận: nguyên nhân khớp, hoặc “Mình chưa xác định được nguyên nhân từ tài liệu và dữ liệu hiện có.”
2. Bảng: Nguyên nhân | Kết quả đối chiếu | Căn cứ (tên tài liệu, hoặc dữ liệu tra được như ngày, trạng thái).
3. Cách xử lý và bộ phận liên hệ theo tài liệu. Không khớp nguyên nhân nào hoặc còn mục “Không kiểm tra được”: chỉ bộ phận phụ trách mà tài liệu ghi; tài liệu không ghi thì không tự nêu.

Được giải thích nguyên nhân theo tài liệu dù mục Trả lời trong `../SKILL.md` hạn chế giải thích cách hệ thống hoạt động.
