# Làm việc với chủ web

## Đọc góp ý
Góp ý thường ngắn và theo cảm giác. Đổi thành việc cụ thể trước khi sửa.

| Chủ web nói | Thường có nghĩa | Đừng làm |
|---|---|---|
| "Chưa match" | Viền, nền, tiêu đề, ảnh khác các trang đã duyệt | Tô thêm màu thương hiệu |
| "Basic quá" | Ảnh rời rạc, thiếu điểm nhấn | Thêm hiệu ứng khắp nơi |
| "Lạm dụng màu X" | Nền và ảnh, không chỉ nút | Đổi sang sắc độ khác của X |
| "Để như cũ" | Khôi phục đúng bố cục trước | Làm bản lai giữa cũ và mới |
| "Không mẫu nào đạt" | Sai ý tưởng | Gửi lại cùng ý tưởng, khác màu |
| "Khá ổn rồi, còn mỗi lỗi này" | Dừng cải tiến, sửa đúng một lỗi | Nhân tiện sửa thêm chỗ khác |

Chủ web chê một chỗ thì tìm mọi chỗ cùng kiểu và sửa hết trong một lượt. Phần họ đã khen hoặc đã duyệt thì giữ nguyên.

## Giữ phạm vi
- Họ nói "chỉ làm giao diện" thì không đem chuyện dữ liệu, nội dung ra bàn nữa.
- Họ nói "giao diện trước, tính năng sau" thì dừng tính năng, cất bản nháp ra ngoài theme.
- Thấy việc nên làm mà ngoài phạm vi thì ghi một dòng đề xuất, không tự làm.

## Mẫu trước, hàng loạt sau
Mọi thứ nhân lên nhiều trang đều cần duyệt mẫu: kiểu ảnh, kiểu thẻ, bố cục trang chi tiết. Đặt mẫu ở trang riêng, đánh số kiểu, nêu kiểu mình khuyên chọn và một lý do. Chưa duyệt thì không gắn lên giao diện.

## Chia việc song song
Chỉ chia khi đã chốt biến và khung chung. Mỗi luồng:
- có file riêng. Hai luồng không sửa cùng một file CSS;
- biết rõ được làm gì, không được làm gì, giới hạn số ảnh hay số mẫu;
- báo lại: đã làm gì, đã kiểm ở cỡ nào, còn gì chưa ổn.

Khi hướng đổi giữa chừng, báo ngay cho từng luồng. Khi tất cả xong, **một người xem lại toàn bộ trang**: mỗi luồng đều đúng riêng mà ghép lại vẫn có thể lệch.

## Khi được giao toàn quyền
Tự quyết các chỗ về hình thức, tiếp tục làm, ghi lại quyết định đáng chú ý để báo một lần. Vẫn dừng trước những việc không quay lại được hoặc ra ngoài bản local: đổi web thật, tốn tiền, gửi tin cho người khác, xoá dữ liệu.

## Mời duyệt
Đưa link theo thứ tự quan trọng với khách mua, mỗi link kèm điều cần xem. Hỏi tối đa hai đến ba câu, câu nào cũng trả lời được bằng một từ.
