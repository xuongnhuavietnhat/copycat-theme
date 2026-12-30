# Dựng từng khối

Tên class và biến dưới đây là ví dụ, đổi theo code của dự án. Biến lấy từ `he-thiet-ke.md`.

## Menu
- Không lặp: mục nào đã có trong menu danh mục thì không đứng riêng trên thanh menu.
- Mỗi mục dẫn tới một trang thật. Mục tên "Tính số lượng" mà bấm vào lại về trang chủ sẽ làm khách tưởng bấm nhầm.
- Nên có Giới thiệu và Liên hệ. Khách mua số lượng lớn hay xem trước khi gọi.
- Kiểm ở vùng 860 đến 1100px, nơi thanh menu hay thiếu chỗ và một mục bị ẩn mà không ai để ý.

## Menu lớn (mega menu)
Khung menu bằng đúng khung **nội dung**, không phải khung cộng lề:

```css
.mega { position: absolute; left: 50%; translate: -50% 0; width: min(var(--khung), 100vw - var(--le) * 2);
  max-height: calc(100vh - var(--cao-dau) - 8px); overflow-y: auto; }
```

Mở được bằng bàn phím, đóng bằng Escape, có khoảng trễ nhỏ khi rời chuột để không tắt lúc rê chéo.

## Ảnh sản phẩm đứng yên khi cuộn
```css
@media (min-width: 861px) {
  .chi-tiet { display: grid; grid-template-columns: 1fr 1fr; gap: 40px; align-items: start; }
  .chi-tiet .anh { position: sticky; top: calc(var(--cao-dau) + 20px); }
}
```

`sticky` chỉ thấy được khi cột ảnh **thấp hơn** cột thông tin. Hai cột cao bằng nhau thì code đúng mà ảnh vẫn trôi. Cách sửa là hạ chiều cao cụm ảnh, ví dụ gom ảnh nhỏ về một hàng, chứ không kéo phần mô tả lên cột phải cho dài. Phần tử cha có `overflow: hidden` cũng làm hỏng `sticky`; dùng `overflow: clip`.

## Trang chi tiết
Phần trên là ảnh và thông tin, phần dưới là mô tả kèm cột bên. Bố cục này quen với khách, đổi thì phải có lý do và hỏi trước. Mỗi thông tin xuất hiện một lần: hãng đã có trong bảng thông tin thì không làm thêm khối hãng.

## Xem ảnh lớn
- Gắn cho mọi ảnh trong vùng nội dung, không chỉ ảnh sản phẩm. Lỗi hay gặp là bộ chọn chỉ khớp `article a`, trong khi mô tả sản phẩm không nằm trong `<article>`, nên bấm ảnh lại mở sang tab khác.
- Hiện ngay ảnh nhỏ đã tải, giải mã xong ảnh lớn rồi mới thay. Chờ ảnh lớn rồi mới mở sẽ thấy khựng.
- Chỉ chuyển động `transform` và `opacity`. Bỏ `backdrop-filter: blur`, thứ hay làm giật nhất.

```js
// Ảnh bay từ chỗ bấm ra giữa màn hình. tu = ảnh nhỏ, den = ảnh trong <dialog> đã mở
const nho = tu.getBoundingClientRect(), lon = den.getBoundingClientRect();
if (!matchMedia('(prefers-reduced-motion: reduce)').matches) den.animate([
  { transformOrigin: '0 0', transform: `translate(${nho.x - lon.x}px, ${nho.y - lon.y}px) scale(${nho.width / lon.width}, ${nho.height / lon.height})` },
  { transformOrigin: '0 0', transform: 'none' }
], { duration: 380, easing: 'cubic-bezier(.22,.8,.24,1)' });
```

Dùng `<dialog>` và `showModal()` để có sẵn Escape và giữ con trỏ bàn phím trong hộp.

## Hiện dần khi cuộn
```css
@media (prefers-reduced-motion: no-preference) {
  .cho-hien { opacity: 0; transform: translateY(26px); }
  .cho-hien.da-hien { opacity: 1; transform: none; transition: opacity .6s, transform .6s; }
}
```
```js
const io = new IntersectionObserver(l => l.forEach(x => {
  if (x.isIntersecting) { x.target.classList.add('da-hien'); io.unobserve(x.target); }
}), { rootMargin: '0px 0px -8% 0px', threshold: .05 });
document.querySelectorAll('main section > *').forEach(e => {
  if (e.getBoundingClientRect().top > innerHeight) { e.classList.add('cho-hien'); io.observe(e); }
});
```
JavaScript gắn lớp ẩn, nên khi JS hỏng trang vẫn đọc được. Phần đã nằm trong màn hình đầu không ẩn, tránh chớp và không làm chậm ảnh chính. Mỗi phần tử chỉ hiện dần một lần.

## Thẻ hàng
- Ảnh vuông, khai `width` và `height`, `object-fit: contain` nếu món hàng có nhiều hình dáng.
- Tên tối đa hai dòng, nút nằm thẳng hàng ở đáy các thẻ.
- Đã thêm vào danh sách thì đổi chữ nút thành "Đã chọn", bấm lần nữa để mở danh sách.
- Thẻ do PHP và JavaScript vẽ phải giống nhau. Kiểm bằng cách bấm lọc rồi so lại.

## Báo giá thay cho giỏ hàng
Hợp với web bán sỉ, không hiện giá:

1. Trang chi tiết: chọn cỡ, ô số lượng, nút nhanh 20, 50, 100, 200, gợi ý theo số khách.
2. Danh sách đã chọn: sửa số lượng, bỏ món, ghi chú. Lưu trong trình duyệt của khách.
3. Hai hành động tách bạch: một nút **gửi báo giá**, một nút **liên hệ**. Nhiều nút ngang hàng làm khách phân vân.

Khi gửi:
- Chỉ bắt buộc số điện thoại. Báo lỗi ngay dưới ô và đưa con trỏ về ô đó.
- Máy chủ tự tra lại tên hàng theo mã, không tin dữ liệu trình duyệt gửi lên.
- Có ô bẫy bot, giới hạn số lần gửi, chống gửi trùng.
- Gửi hỏng thì nói rõ là chưa gửi được và chỉ cách khác. Không báo "đã gửi" khi chưa chắc.
- Token của kênh nhận tin nằm ở máy chủ, chủ web tự nhập trong trang quản trị và có nút gửi thử.
- Với khách chỉ nói "gửi tới cửa hàng" nếu tên kênh nhận tin làm họ e ngại, nhưng trang bảo mật phải nói đúng dữ liệu nào được gửi đi và có lưu hay không.

## Nút nổi và thanh dưới điện thoại
- Đo bề rộng còn trống ngoài khung nội dung. Màn hình laptop thường không còn chỗ, khi đó đưa nút vào thanh menu.
- Thanh dưới điện thoại: tối đa ba nút, chừa `env(safe-area-inset-bottom)`, và chừa đệm cuối trang bằng chiều cao thanh.
- Mở bộ lọc hay hộp thoại thì thanh này không được che nút của hộp.

## File tĩnh và cache
Thay ảnh hay CSS mà giữ nguyên tên thì trình duyệt vẫn dùng bản cũ. Gắn phiên bản theo thời gian sửa:

```php
function web_tep( $f ) {
	$p = get_stylesheet_directory() . '/' . $f;
	return get_stylesheet_directory_uri() . '/' . $f . ( is_file( $p ) ? '?v=' . filemtime( $p ) : '' );
}
```

Có bản JS nén thì ghi mã băm của bản gốc ở đầu file nén, và chỉ dùng bản nén khi mã khớp. Nhờ vậy sửa bản gốc mà quên nén lại thì web vẫn chạy bản mới.
