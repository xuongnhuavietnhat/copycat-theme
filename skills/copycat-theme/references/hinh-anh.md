# Hình ảnh

## Trước khi thay ảnh đang có
Hỏi hoặc kiểm tra: ảnh sản phẩm và ảnh bài viết đã được Google lập chỉ mục chưa, có in sẵn thương hiệu không, chủ web có hài lòng không. Thường thì **giữ ảnh sản phẩm, chỉ làm mới ảnh trang trí** là lựa chọn ít rủi ro nhất. Hãy chốt điều này trước khi bỏ công làm mẫu.

## Phân loại

| Loại | Dùng ảnh gì |
|---|---|
| Nền, đầu trang, danh mục, trang trí | Ảnh tự làm hoặc AI, cùng một phong cách |
| Sản phẩm | Ảnh chụp thật. Ảnh AI dễ sai cỡ, sai chi tiết, làm khách hiểu nhầm món hàng |
| Cửa hàng, kho, con người | Ảnh thật. Không có thì bỏ khối đó |
| Bìa bài viết | Theo thói quen của chủ web. Có người cần tiêu đề, tên web và số điện thoại ngay trên ảnh |

## Làm ảnh AI cho cả bộ
1. Viết một câu mô tả bối cảnh chung (tường, mặt bàn, hướng sáng, góc máy) và dùng lại nguyên văn cho mọi ảnh.
2. Bối cảnh phải hợp tông trang. Chốt một ảnh đầu trang và một ảnh danh mục trước khi làm cả bộ.
3. Chừa chỗ trống ở phía sẽ đặt chữ. Khung hình ngang và dọc cần hai ảnh, vì cắt ảnh ngang cho điện thoại hay mất chủ thể.
4. Xem từng ảnh ở cỡ thật: chữ lạ, vật dính nhau, tay thừa, mép vỡ.
5. Lệnh tạo ảnh báo trạng thái không rõ thì kiểm tra lại lệnh đó. Tạo lại ngay có thể bị tính tiền hai lần.
6. Nói với chủ web đây là ảnh minh hoạ.

## Xử lý hàng loạt
**Làm mẫu, duyệt, rồi mới chạy hết.** Chọn 6 đến 8 món gồm cả ca khó: đồ trắng trên nền xám, nền màu, đồ trong suốt, vật rất dài. Làm 2 đến 3 kiểu khác hẳn nhau trên cùng các món đó và đặt ở một trang xem riêng, chưa gắn vào giao diện.

Khi bị chê cả bộ mẫu, xem lại vì sao hỏng rồi đổi cách làm. Đổi màu nền của cùng một ý tưởng thường bị chê tiếp.

Trước khi chạy hết, báo thời gian, dung lượng, tỉ lệ món máy làm không sạch, và cách quay lại ảnh cũ.

## Xuất ảnh
- WebP hoặc AVIF, nhiều cỡ với `srcset` và `sizes` đúng bề rộng thật.
- Ảnh lớn nhất màn hình đầu: `fetchpriority="high"`, không `loading="lazy"`. Ảnh còn lại `loading="lazy"`.
- Luôn khai `width` và `height` để trang không nhảy.
- Ảnh cắt nền: xem trên cả nền sáng và nền đậm để thấy viền trắng hoặc lỗ thủng.
