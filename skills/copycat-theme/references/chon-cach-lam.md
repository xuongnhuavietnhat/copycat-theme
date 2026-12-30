# Chọn cách làm và dựng bản local

## Chọn cách làm

| Tình trạng | Nên làm |
|---|---|
| Web đang chạy, có dữ liệu, URL đã có khách và Google biết | Giữ nền tảng, dữ liệu và URL. Chỉ thay lớp giao diện (theme con, template, CSS, JS) |
| Web mới, nội dung ít, có người quen React | Framework mà nhóm đang dùng |
| Web mới, chủ web tự sửa nội dung | CMS có trang quản trị, ví dụ WordPress, và theme gọn |
| Chỉ cần một trang giới thiệu | HTML, CSS tĩnh |

Trước khi đề xuất, xem web thật chứ đừng chỉ tin tài liệu dự án. Tài liệu có thể ghi "chưa lên mạng" trong khi web đã chạy với hàng nghìn trang.

## Có nên dùng repo clone giao diện?
Tự hỏi: công cụ này xuất ra gì, và cái đó có chạy được trên nền tảng của mình không?

| Loại công cụ | Xuất ra | Hợp khi |
|---|---|---|
| Mẫu clone web bằng AI, ví dụ `ai-website-cloner-template` | Ứng dụng Next.js | Làm web mới bằng React |
| Ảnh chụp thành code, ví dụ `screenshot-to-code` | HTML, React, Vue của từng màn hình | Dựng nhanh một trang mẫu tĩnh |
| Clone sang block theme WordPress | Nội dung tĩnh từng phần | Web giới thiệu ít trang, không có dữ liệu sản phẩm |
| Công cụ dịch ngược phần mềm | Bằng chứng phân tích | Tìm hiểu logic ẩn. Không phải công cụ dựng giao diện |

Web có hàng trăm sản phẩm thì phần tốn công là ghép giao diện vào dữ liệu, bộ lọc và URL. Không công cụ nào ở trên làm giúp phần đó. Vẫn nên học quy trình của chúng: đo, dựng từng phần, so ảnh ở cùng cỡ màn hình.

Trước khi khuyên dùng repo, đọc README, giấy phép, ngày cập nhật, và nói rõ là mới đọc hay đã chạy thử. Muốn tải hay cài gì thì hỏi trước.

## Dựng bản local

1. Xem dung lượng và xin phép tải. Quyền "tải về xem" không phải quyền sửa trên hosting.
2. Lấy theme, plugin cần cho giao diện và bản xuất cơ sở dữ liệu. Kiểm tra đủ số file, file nén không hỏng, cuối bản xuất có dòng kết thúc.
3. Cất bản gốc vào thư mục ngoài git. Bản này có tài khoản người dùng và cài đặt, không bao giờ commit.
4. Giữ riêng một bản theme gốc chưa sửa. Sau này cần nó để so khác biệt và để quay lại.
5. Nhập vào local, đổi địa chỉ bằng công cụ hiểu dữ liệu tuần tự hoá (WordPress: `wp search-replace`), không thay chuỗi trong file SQL.
6. Khoá bản local để nó không tác động ra ngoài:

```php
// wp-config.php của bản local. Không bao giờ đưa các dòng này lên web thật.
define( 'WP_HTTP_BLOCK_EXTERNAL', true );
define( 'WP_ACCESSIBLE_HOSTS', 'web.local' );
define( 'DISABLE_WP_CRON', true );          // bài hẹn giờ không tự đăng
define( 'AUTOMATIC_UPDATER_DISABLED', true );
```

Thêm một mu-plugin chỉ ở local để chặn `wp_mail` và tắt cho phép tìm kiếm lập chỉ mục.

7. Ghi lại danh sách "chỉ có ở local" ngay từ đầu. Lúc đưa lên web phải loại đúng danh sách này.

## Đọc theme cũ trước khi viết
- Mẫu trang nào phục vụ loại URL nào.
- Thẻ hàng được vẽ ở đâu. Danh sách có bộ lọc thường vẽ thẻ **hai nơi**, một bằng PHP và một bằng JavaScript. Sửa một nơi thì sau khi lọc thẻ trở về kiểu cũ.
- CSS, JS được nạp thế nào, có bản nén hay cache nào giữ bản cũ không.
- Những gì chủ web đã cố ý bỏ hoặc ẩn. Đọc ghi chú trong code trước khi bật lại.
