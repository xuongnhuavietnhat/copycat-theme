# Đưa lên web thật

Chỉ bắt đầu khi chủ web đã nói đồng ý cho lần này. Lần sau hỏi lại.

## Trước khi đổi
1. **Web thật có đổi từ lúc chép về không?** So theme đang chạy với bản gốc đã cất. Có người sửa thêm thì gộp vào, không ghi đè.
2. **Sao lưu** theme đang chạy, và cơ sở dữ liệu nếu có đổi nội dung hay cài đặt. Để ngoài thư mục công khai của web.
3. **Đóng gói** đúng phần giao diện. Loại danh sách "chỉ có ở local", trang mẫu duyệt ảnh, bản nháp, file tạm.
4. **Kiểm gói**: cú pháp PHP, bản JS nén khớp bản gốc, không còn tên miền local, không có token.
5. **Phiên bản PHP** mà web thật dùng. Bảng điều khiển hosting có thể hiện một số khác với phiên bản đang chạy.
6. Viết sẵn cách quay lại, từng bước.

## Đổi
Đừng chép đè từng file lên theme đang chạy, vì trong lúc chép khách sẽ gặp trang nửa cũ nửa mới.

1. Tải gói lên một thư mục ngoài vùng công khai, giải nén.
2. So số file và tổng dung lượng với bản ở máy.
3. Đặt quyền 644 cho file, 755 cho thư mục. Có công cụ giải nén để quyền 666.
4. Đổi tên thư mục: theme cũ ra chỗ sao lưu, theme mới vào đúng tên cũ. Web gián đoạn chưa tới một giây.
5. Xoá cache theo đúng thứ tự: plugin cache trước, CDN sau.

## Kiểm tra ngay
- Mỗi loại trang một địa chỉ: mã trả về đúng, có một H1, không có thông báo lỗi, không còn địa chỉ local, vẫn cho phép lập chỉ mục như trước. Địa chỉ bịa trả 404.
- Mọi ảnh, CSS, JS, font của trang chủ trả 200.
- Log lỗi PHP không có dòng mới.
- Xem **bản khách nhận**: mở khi không đăng nhập, không thêm tham số vào địa chỉ. Người quản trị thường được phục vụ bản không cache, và plugin cache có thể cắt bớt CSS mà nó tưởng không dùng. Thử mở menu, hộp thoại, khung lọc trên bản này.
- Đi hết luồng chính. Cài đặt nhập ở local, như token nhận tin, **không tự lên theo**: chủ web phải nhập lại trên web thật.
- Kiểm nhẹ tay, vài yêu cầu một lúc.

## Có lỗi thì sao
Trang trắng, lỗi 500 hoặc khách không liên hệ được: quay lại bản cũ ngay, tìm nguyên nhân sau. Lỗi hình thức nhỏ: sửa ở local, kiểm, rồi đưa riêng file đó lên.

## Báo lại
Nêu việc chủ web phải tự làm ngay ở đầu tin, rồi mới tới phần đã làm, đã kiểm, chưa thử, và chỗ cất bản cũ. Dặn giữ bản cũ vài tuần.
