# Hệ thiết kế

## Bộ biến
Viết biến trước, code khối sau. Không ghi mã màu hay khoảng cách rời trong từng khối.

```css
:root {
  --mau-chinh: #16724a;      /* nút chính, chữ nhấn, link */
  --mau-chinh-dam: #0f4a32;  /* thanh menu, chân trang */
  --nhan: #e0b050;           /* một nút quan trọng nhất trên màn hình */
  --nen: #fff;
  --nen-2: #fbf7ec;          /* nền xen kẽ giữa các khối */
  --chu: #1f2a24;
  --chu-2: #55615a;          /* vẫn phải đạt 4,5:1 trên --nen-2 */
  --vien: #e6e0d2;

  --khung: 1320px;
  --le: 24px;
  --khoi: 72px;              /* đệm trên dưới của khối lớn */
  --bo: 12px;
  --bo-lon: 16px;
  --cao-dau: 64px;           /* chiều cao phần đầu trang dính lại khi cuộn */
}
@media (max-width: 700px) { :root { --le: 16px; --khoi: 48px; } }

.khung { width: min(var(--khung), 100% - var(--le) * 2); margin-inline: auto; }
```

Đây là ví dụ. Màu lấy từ thương hiệu của web đích.

## Tỉ lệ màu
Lỗi hay gặp nhất khi "làm cho có phong cách" là đổ màu thương hiệu lên mọi thứ: dải đầu trang, cột bên, hộp báo giá, khối sản phẩm liên quan, chân menu. Từng khối đều đẹp, cả trang thì nặng và mệt.

Giới hạn nên theo:
- Nền sáng chiếm phần lớn trang.
- Mảng màu đậm lớn chỉ ở thanh menu, ảnh đầu trang chủ và chân trang. Mỗi trang con tối đa thêm một mảng.
- Cột bên, bộ lọc, hộp báo giá, sản phẩm liên quan: nền sáng, viền mảnh. Màu nằm ở nút và chữ nhấn.
- Màu nhấn mạnh nhất dành cho một hành động chính trên mỗi màn hình.
- Ảnh cũng là màu. Hai chục ảnh có tường xanh đậm làm trang nặng màu dù CSS đã sạch.

Kiểm tra nhanh: thu trang về 25% và nheo mắt. Màu đậm chiếm quá khoảng một phần năm thì bớt.

## Chữ
- Font phải có đủ dấu tiếng Việt ở mọi độ đậm sẽ dùng. Thử với `Ữ ẵ ợ ỹ Ộ`. Thiếu một độ đậm, chữ sẽ nhảy sang font khác giữa câu.
- Thân bài 16 đến 17px, giãn dòng 1,5 đến 1,7. Tiêu đề tiếng Việt cần giãn dòng từ 1,15 trở lên để dấu không chạm nhau.
- `text-wrap: balance` cho tiêu đề ngắn, `text-wrap: pretty` cho tiêu đề dài và đoạn văn.
- H2 của trang con cùng cỡ, cùng màu với H2 trang chủ.

## Đồng nhất giữa các trang
Người xem nhận ra sự lệch kiểu ở trang phụ trước tiên. Mọi loại trang phải dùng chung: khung, phần đầu trang con, thẻ, nút, viền, bo góc, khoảng cách khối, kiểu tiêu đề.

Danh sách loại trang cần kiểm: trang chủ, danh sách gốc, danh mục, danh mục con, chi tiết (có một lựa chọn và nhiều lựa chọn), thương hiệu, danh sách bài, bài viết, tác giả, giới thiệu, liên hệ, chính sách, tìm kiếm có và không có kết quả, 404.

## Cho chủ web duyệt hướng
Đưa ba màn hình thật (đầu trang chủ, danh sách, chi tiết), cả máy tính và điện thoại, kèm hai câu: "Tông màu này được chưa?" và "Bố cục trang chi tiết này được chưa?". Có phản hồi rồi mới làm tiếp. Từ như "sang", "đẹp như mẫu" rất dễ hiểu sai, nên chốt bằng hình chứ không chốt bằng lời.
