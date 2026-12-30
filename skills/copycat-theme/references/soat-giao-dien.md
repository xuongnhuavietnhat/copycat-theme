# Soát giao diện

Ba lượt, theo thứ tự: máy đo, mắt nhìn, tay dùng. Bỏ lượt nào thì nói rõ khi báo kết quả.

## Lượt 1: máy đo
```bash
python scripts/copycat.py do http://web.local --khung ".container" --trang . danh-muc/ danh-muc/nhom/ chi-tiet-mot-co/ chi-tiet-nhieu-co/ gioi-thieu/ lien-he/ bai-viet/ "?s=ghe" trang-khong-co/
```

- Đưa đủ mọi loại trang, không chỉ trang chủ. Mỗi loại một đến hai địa chỉ thật.
- Cỡ mặc định: 1440, 1024, 768, 390, 360. Thêm 1366 và 1920 cho lượt cuối. Theme có điểm gãy riêng thì đo ngay trên và dưới điểm đó.
- Dòng "KHÔNG ĐO ĐƯỢC" nghĩa là chưa kiểm, không phải đạt.
- "khung lệch nhau" có thể là cố ý, ví dụ bài viết hẹp hơn cho dễ đọc. Lệch vài px thì gần như luôn là lỗi.
- Bản local yếu có thể trả 502 khi bị gọi dồn. Giảm `--luong` rồi đo lại trước khi kết luận trang hỏng.

## Lượt 2: mắt nhìn
Chụp từng nhóm trang và **mở ảnh ra xem**. Máy đo không biết trang xấu.

- Các trang cạnh nhau có giống một nhà không: tiêu đề, thẻ, nút, viền, nền.
- Màu đậm có chiếm quá nhiều không.
- Tiêu đề xuống dòng thế nào, có rớt một chữ lẻ không, có bị bó hẹp vô lý không.
- Ảnh có bị cắt mất chủ thể, có đè lên chữ không.
- Khoảng cách giữa các khối có đều không, có khoảng trống vô cớ không.
- Nội dung dài nhất và ngắn nhất: tên hai dòng, thiếu ảnh, danh sách chỉ có một món.
- Tablet: hay bị bỏ quên, thường thừa cột trống hoặc thẻ quá to.

## Lượt 3: tay dùng
Mở trình duyệt, làm đúng như khách:

1. Mở menu, rê chuột xuống mục cuối, bấm.
2. Lọc danh sách, bỏ lọc, so số lượng. Trên điện thoại mở khung lọc, xem nút xác nhận có bị che không.
3. Mở ảnh lớn, chuyển ảnh, đóng bằng Escape. Thử cả ảnh trong phần mô tả.
4. Đi hết luồng chính: chọn cỡ, số lượng, thêm, sửa danh sách, gửi. Thử bỏ trống và nhập sai.
5. Dùng phím Tab đi qua đầu trang: thấy rõ đang ở đâu.
6. Bật chế độ giảm chuyển động của hệ điều hành và xem lại trang chủ.
7. Xem console có lỗi không.

Gửi thử thì dùng kênh nhận giả ở local hoặc hỏi chủ web trước. Dọn dữ liệu thử sau khi xong.

Máy tính không thay được điện thoại thật: thanh địa chỉ co giãn, mở app nhắn tin, bàn phím che ô nhập. Nhờ chủ web thử và ghi là "chưa thử".

## Rà tính năng
Sau khi giao diện ổn, lập bảng ngắn: thiếu gì so với nhu cầu khách, thừa gì, cần nâng cấp gì. Chỉ đề xuất, chờ chủ web chọn rồi mới làm.
