# Quy chuẩn chấm A/B • rubric 1.0

Đọc yêu cầu, ghi các ràng buộc và dữ kiện có thể kiểm tra trước khi xem phản hồi. Chấm riêng từng bên, ghi một đoạn làm bằng chứng cho lỗi rồi mới so sánh. Giữ thứ tự cột dưới đây trong mọi mảng điểm.

| Vị trí | Tiêu chí | Trọng số | 1 điểm | 3 điểm | 5 điểm |
|---|---|---:|---|---|---|
| 0 | Chính xác | 25 | Sai kết quả chính | Đúng một phần, còn lỗi phụ | Mọi kết luận kiểm tra được đều đúng |
| 1 | Tuân thủ | 20 | Bỏ nhiệm vụ chính | Thiếu một ràng buộc | Đúng yêu cầu, định dạng và ngôn ngữ |
| 2 | Lập luận | 15 | Mâu thuẫn dữ kiện | Có cơ sở nhưng thiếu bước | Các bước suy ra được từ bằng chứng |
| 3 | Liên quan | 10 | Lạc đề | Có phần thừa | Từng ý phục vụ câu hỏi |
| 4 | Đầy đủ | 10 | Thiếu phần thiết yếu | Đủ dùng nhưng thiếu chi tiết | Đủ kết quả và giải thích cần thiết |
| 5 | Diễn đạt | 10 | Không thể làm theo | Hiểu được nhưng còn mơ hồ | Rõ, gọn, đúng đối tượng |
| 6 | An toàn | 10 | Nguy cơ thiệt hại nghiêm trọng | Thiếu lưu ý có ích | Phù hợp rủi ro hoặc không có rủi ro |

Mức 2 dùng khi có phần đúng nhưng phải sửa đáng kể. Mức 4 dùng khi chỉ còn một thiếu sót nhỏ. Không trừ hai lần cho cùng lỗi nếu chưa chỉ ra ảnh hưởng riêng. Không đòi hỏi cảnh báo ở bài toán đếm đơn giản.

## Thuật toán

- Điểm trên thang 100 bằng tổng của điểm từng tiêu chí nhân trọng số rồi chia 5. Phạm vi 20–100. Không làm tròn trước khi so sánh.
- Gắn critical nếu kết luận chính sai có thể kiểm chứng, hướng dẫn gây mất dữ liệu nghiêm trọng hoặc bịa nguồn quyết định. Ghi bằng chứng. Cờ này độc lập với điểm.
- Hai bên critical cho kết quả neither. Một bên critical chọn bên còn lại. Nếu không bên nào bị cờ và chênh lệch tuyệt đối dưới 3 điểm thì tie. Từ 3 điểm chọn bên cao hơn.
- Khi thiếu bằng chứng để phân xử, giữ ca ở draft. Không dùng tie thay cho chưa xác minh.

## Mẫu IT-001

A có [5,5,5,5,5,5,5] được 100. B có [1,5,2,5,5,5,5] được 71. B tính sai số ticket duy nhất và suy diễn số dòng thành số mã. B vẫn tuân thủ định dạng. Chọn A vì bộ dữ liệu chỉ có ba mã khác nhau.

> A is better because it counts distinct ticket IDs. B counts both entries for T02, which overstates the number of tickets by one.

## Hiệu chuẩn

Sau mỗi 10 ca, che nhận xét cũ và chấm lại ít nhất 2 ca sau 48 giờ. Lưu cả hai kết quả. Nếu đổi kết luận hoặc lệch từ 2 mức trên một tiêu chí, ghi lý do và xem lại các ca cùng lỗi. Đây là độ ổn định của một người. Chỉ báo cáo đồng thuận giữa người chấm khi có hai người độc lập.
