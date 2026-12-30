# Lỗi thường gặp

Tất cả đều từ dự án thật. Tìm theo triệu chứng, **xác nhận nguyên nhân** rồi mới sửa, sau đó tìm chỗ khác mắc cùng lỗi.

## Bố cục

| Triệu chứng | Nguyên nhân hay gặp | Cách sửa |
|---|---|---|
| Menu lớn rộng hơn nội dung | Dùng bề rộng khung có tính cả lề | Trừ lề hai bên, xem `dung-khoi.md` |
| Thanh cuối chân trang rộng hơn khung | Khối riêng đặt `max-width: none` | Dùng lại lớp khung chung |
| Điện thoại cuộn ngang được một chút | Ảnh trang trí thò ra ngoài | `overflow: clip` ở khối chứa. Đừng đặt `overflow-x: hidden` cho `body`, nó giấu lỗi và làm hỏng `sticky` |
| Ảnh không đứng yên khi cuộn | Hai cột cao gần bằng nhau, hoặc cha có `overflow: hidden` | Hạ chiều cao cụm ảnh; đổi sang `overflow: clip` |
| Thanh dưới điện thoại che nút trong khung lọc | Cha đặt `position` và `z-index`, tạo lớp xếp chồng riêng nên `z-index` của khung lọc vô hiệu | Bỏ `z-index` ở cha, hoặc đưa khung lọc vào `<dialog>` |
| Tiêu đề xuống dòng dù còn trống nhiều | Giới hạn bề rộng dành cho trang có ảnh bên cạnh lại áp cho mọi trang | Chỉ giới hạn khi thật sự có ảnh đứng cạnh |
| Tiêu đề rớt một chữ xuống dòng cuối | Trình duyệt ngắt dòng theo mặc định | `text-wrap: pretty` hoặc `balance` |
| Số điện thoại gãy hai dòng | Không khoá ngắt dòng | `white-space: nowrap` |
| Khối thừa khoảng trống lớn | Quy tắc chung `.section` đè khoảng cách riêng của trang con | Đặt khoảng cách theo loại trang, kiểm lại từng trang |
| Cột bên trống trơ | Chuyển nội dung sang cột khác để làm hiệu ứng | Trả bố cục cũ, giải quyết hiệu ứng bằng cách khác |

## Hình thức

| Triệu chứng | Nguyên nhân hay gặp | Cách sửa |
|---|---|---|
| Trang chủ đẹp, trang con như web khác | Chỉ thiết kế trang chủ | Làm phần đầu trang con, thẻ, tiêu đề dùng chung rồi áp cho mọi loại trang |
| Trang nặng, bí | Màu thương hiệu phủ quá nhiều khối và ảnh | Theo giới hạn màu ở `he-thiet-ke.md`, đổi cả ảnh có nền đậm |
| Phong cách sang nhưng ảnh sơ sài | Ảnh mỗi nơi một kiểu | Một mô tả bối cảnh chung cho cả bộ ảnh |
| Tiêu đề hiện hai lần | Ảnh bìa in sẵn tiêu đề, đặt sát H1 | Chọn một: bìa không chữ, hoặc không đặt bìa ngay dưới H1. Hỏi chủ web trước |
| Khối lặp thông tin | Thêm khối cho đủ như mẫu | Mỗi thông tin một chỗ |
| Icon, bo góc, bóng mỗi trang một kiểu | Nhiều người hoặc nhiều luồng cùng làm | Chốt biến trước, chỉ một nơi được khai biến |

## Tương tác

| Triệu chứng | Nguyên nhân hay gặp | Cách sửa |
|---|---|---|
| Bấm ảnh trong bài lại mở tab mới | Bộ chọn không khớp vùng mô tả sản phẩm | Mở rộng bộ chọn, thử ở từng loại trang |
| Mở ảnh lớn bị khựng | Chờ tải ảnh lớn, làm mờ nền | Hiện ảnh nhỏ trước, bỏ làm mờ |
| Lọc xong thẻ đổi kiểu | Thẻ vẽ ở hai nơi, mới sửa một | Sửa cả hai |
| Nút chép không chạy ở local | Trình duyệt chỉ cho chép trên `https` hoặc `localhost` | Không phải lỗi. Có câu báo khi chép không được |
| Trang trống khi cuộn nhanh | Hiệu ứng hiện dần chậm, độ trễ dài | Rút thời gian, chỉ chạy một lần, không ẩn màn hình đầu |
| Mục menu biến mất ở laptop nhỏ | Có quy tắc ẩn ở một khoảng bề rộng | Đo ngay trên và dưới từng điểm gãy |

## Sửa rồi mà không thấy đổi

1. Trình duyệt giữ file cũ cùng tên: gắn `?v=`.
2. Web đang nạp bản nén cũ: tạo lại bản nén.
3. Cache CSS trong cơ sở dữ liệu, plugin cache, CDN: xoá đúng lớp đang giữ.
4. File CSS nạp sau đè lại: xem thứ tự nạp và độ ưu tiên trong DevTools trước khi thêm `!important`.
5. Lỗi cú pháp khiến lệnh không ghi được file, nên vẫn đang xem bản cũ. Kiểm tra file thật sự đã đổi.

## Lỗi khi làm việc trên máy

| Triệu chứng | Nguyên nhân | Cách xử lý |
|---|---|---|
| Local chậm khoảng 2 giây mỗi trang trên Windows | Phân giải tên miền `.local` | Gọi thẳng `127.0.0.1` kèm header `Host`. Đừng đi tối ưu theme vì con số này |
| Nhiều trang trả 502 khi quét | Gọi local quá dồn | Hai đến bốn yêu cầu cùng lúc, có thử lại |
| Ảnh chụp trắng, đường dẫn thành `C:/Program Files/Git/...` | Git Bash đổi tham số bắt đầu bằng `/` | Bỏ dấu `/` đầu |
| Chụp "điện thoại" mà bố cục lạ | Cửa sổ Chrome không nhỏ hơn khoảng 500px | Đặt trang trong iframe đúng bề rộng, như `copycat.py` |
| Đo ra toàn số đẹp | Đo lúc trang chưa tải, hoặc bộ chọn không khớp gì | In mã trả về và số phần tử tìm thấy |
| Python báo lỗi khi in tiếng Việt | Bảng mã mặc định của Windows | `PYTHONIOENCODING=utf8` |
