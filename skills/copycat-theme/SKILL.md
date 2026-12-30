---
name: copycat-theme
description: Học giao diện của một website mẫu rồi làm giao diện riêng cho website của mình, từ phân tích trang mẫu, chọn cách làm, dựng hệ thiết kế, code từng khối, soát lỗi trên máy tính và điện thoại, tới đưa lên web thật. Có công cụ đo thông số trang mẫu, đo tràn ngang, lệch khung, tương phản và chụp nhiều cỡ màn hình. Dùng khi người dùng gõ /copycat-theme, đưa link một website và nói "làm giao diện giống trang này", "clone giao diện", "học theo giao diện", "làm lại giao diện web", hoặc nhờ soát và sửa giao diện bị lệch, tràn, không đồng nhất.
argument-hint: "[link trang mẫu] [website hoặc thư mục của mình] | phan-tich | soat | sua | len-web"
---

# Copycat theme

Học **cách làm** của trang mẫu rồi làm ra giao diện **của riêng website đích**. Kết quả tốt là khách của trang mẫu nhìn vào không nhầm, còn chủ web thấy đúng cái hay mình muốn học.

Bộ này chỉ lo phần giao diện: bố cục, hình thức, chuyển động, thao tác. Không lo nội dung SEO hay kho dữ liệu.

## Luật không được bỏ qua

1. **Học bố cục, không lấy tài sản.** Không dùng logo, ảnh, câu chữ, hình vẽ, font có bản quyền hay mã nguồn của trang mẫu. Không làm trang khiến người xem tưởng là thương hiệu khác, không làm trang giả để thu thông tin đăng nhập hay thanh toán. Người dùng muốn bản sao y hệt của trang người khác thì từ chối phần đó và đề nghị làm giao diện riêng.
2. **Web thật chỉ đổi khi chủ web nói đồng ý.** Câu "bạn toàn quyền quyết" khi đang làm bản local chỉ có hiệu lực với bản local.
3. **Sao lưu trước, xem kỹ trước khi xoá.** Hosting có thể chứa website khác của chủ web, không đụng tới.
4. **Mật khẩu, token, khoá API do chủ web tự nhập.** Không xin qua chat, không ghi vào code.
5. **Không bịa nội dung để trang trông đầy.** Không tự thêm đánh giá, số liệu, giá, chứng nhận, thông số. Ảnh AI là ảnh minh hoạ, không thay cho ảnh thật của cửa hàng.
6. **Chỉ báo điều đã kiểm tra.** Nói rõ đã xem trang nào, cỡ màn hình nào, và cái gì chưa thử.

## Chọn việc

| Người dùng muốn | Làm | Đọc |
|---|---|---|
| Làm giao diện theo một trang mẫu | Đủ các bước 1 đến 8 | theo từng bước |
| Chỉ phân tích trang mẫu (`phan-tich`) | Bước 1, 2 | `phan-tich-mau.md`, `chon-cach-lam.md` |
| Soát giao diện đang có (`soat`) | Bước 6 | `soat-giao-dien.md`, `loi-thuong-gap.md` |
| Sửa một lỗi cụ thể (`sua`) | Tìm nguyên nhân rồi sửa | `loi-thuong-gap.md` |
| Đưa giao diện đã duyệt lên web (`len-web`) | Bước 8 | `len-web.md` |

Các file nằm trong `references/`. Chỉ đọc file của bước đang làm.

## Các bước

### 1. Hỏi đúng, rồi phân tích trang mẫu
Tự tìm hiểu trước, chỉ hỏi những điều làm đổi kết quả, gộp một lần: thích điều gì nhất ở trang mẫu, có giữ màu thương hiệu của mình không, ai duyệt, web đang chạy hay làm mới.

Đo trang mẫu bằng công cụ, sau đó mở bằng trình duyệt để xem chuyển động và thao tác. Kết quả là một bảng: khối nào **giữ ý tưởng**, khối nào **bỏ**, khối nào **làm khác cho hợp ngành**. Xem `references/phan-tich-mau.md`.

### 2. Chọn cách làm
Web đang có dữ liệu và URL thì chỉ thay lớp giao diện, không dựng web mới. Xem `references/chon-cach-lam.md`.

### 3. Dựng bản local từ dữ liệu thật
Sao lưu, chép về máy, chặn email và lịch chạy tự động. Dữ liệu mẫu tự bịa sẽ giấu mất các lỗi như tên quá dài, thiếu ảnh, một cỡ và nhiều cỡ. Xem `references/chon-cach-lam.md`.

### 4. Chốt hướng trên ba màn hình
Viết bộ biến thiết kế, rồi chỉ làm **đầu trang chủ, trang danh sách và trang chi tiết** ở mức đủ nhìn. Cho chủ web xem ba màn hình này trước khi làm tiếp. Đây là chỗ tiết kiệm công nhất: sai tông màu ở bước này sửa vài dòng, sai sau khi làm xong mười trang thì phải sửa cả mười. Xem `references/he-thiet-ke.md`.

### 5. Dựng từng khối
Thứ tự: khung trang (đầu trang, menu, chân trang), trang chủ, danh sách, chi tiết, các trang phụ, tìm kiếm rỗng và 404. Mọi loại trang dùng chung một bộ thẻ, nút, tiêu đề. Xem `references/dung-khoi.md`; phần ảnh ở `references/hinh-anh.md`.

### 6. Soát
Đo bằng máy, xem bằng mắt, rồi dùng thử như khách. Sửa xong thì đo lại. Xem `references/soat-giao-dien.md` và `references/loi-thuong-gap.md`.

### 7. Nhận góp ý
Sửa đúng điều được nói, tìm chỗ khác mắc cùng lỗi, giữ nguyên phần đã được khen. Xem `references/lam-voi-chu-web.md`.

### 8. Đưa lên web
Chỉ khi có lời đồng ý rõ ràng. Có đường lui trước khi đổi, đổi nhanh, kiểm tra trên bản mà khách nhận. Xem `references/len-web.md`.

## Công cụ

`scripts/copycat.py` cần Python 3.9 trở lên và Chrome, không cài thêm gì. Đường dẫn tính từ thư mục của skill này.

```bash
# Thông số của trang mẫu: phông, màu, khung, khoảng cách, hiệu ứng, danh sách khối
python scripts/copycat.py thong-so https://trang-mau.example/

# Soát giao diện của mình trên 5 cỡ màn hình
python scripts/copycat.py do http://web.local --trang . danh-muc/ san-pham-a/ lien-he/ --khung ".container"

# Chụp các trang đặt cạnh nhau, ở cỡ điện thoại, sau khi cuộn 700px
python scripts/copycat.py chup http://web.local --trang . danh-muc/ --rong 390 --cuon 700 --ra anh-chup
```

- `.` là trang chủ. Git Bash trên Windows đổi `/lien-he/` thành đường dẫn ổ đĩa, nên viết `lien-he/`.
- Tên miền `.local` trên Windows phân giải chậm khoảng 2 giây: thêm `--ip 127.0.0.1`.
- `do` trả mã thoát 1 khi có tràn ngang, ảnh hỏng, trang lỗi 5xx hoặc không đo được. Nút nhỏ, chữ nhỏ, tương phản và lệch khung là gợi ý để người xem xét.
- Công cụ không thấy được: chữ nằm trên ảnh nền có đủ tương phản không, menu lúc mở, trang cần đăng nhập. Những thứ này xem bằng trình duyệt.
- Mỗi lần đo trang của người khác chỉ mở một trang. Không quét cả website của họ.

## Báo kết quả

Mở đầu bằng điều chủ web cần biết nhất, kèm link để xem. Sau đó là phần đã đổi theo từng trang, phần chưa thử, và việc cần họ quyết. Không dán số đo dài dòng, không gọi tên class.
