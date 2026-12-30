# copycat-theme

Bộ skill cho Claude Code giúp bạn **học giao diện của một website mẫu rồi làm ra giao diện riêng** cho website và ngành nghề của mình.

Nội dung rút ra từ một dự án thật: làm lại giao diện một website bán sỉ hơn 1.000 sản phẩm, từ lúc xem trang mẫu tới khi chạy trên web thật, kể cả những lần làm sai và bị yêu cầu làm lại.

## Bộ này giúp gì

| Giai đoạn | Có sẵn |
|---|---|
| Phân tích trang mẫu | Đo phông, màu, khung, khoảng cách, hiệu ứng; bảng chọn nên học gì, bỏ gì |
| Chọn cách làm | Khi nào giữ web cũ, khi nào làm mới, khi nào repo clone giao diện có ích |
| Hệ thiết kế | Bộ biến, giới hạn màu, chữ tiếng Việt, giữ mọi trang cùng một kiểu |
| Dựng khối | Menu lớn, ảnh đứng yên khi cuộn, xem ảnh lớn, hiện dần, danh sách báo giá |
| Hình ảnh | Khi nào giữ ảnh cũ, cách làm ảnh AI đồng bộ, duyệt mẫu trước khi chạy hàng loạt |
| Soát và sửa lỗi | Công cụ đo 5 cỡ màn hình, bảng lỗi thường gặp kèm nguyên nhân |
| Đưa lên web | Sao lưu, đổi nhanh, kiểm tra bản khách nhận, cách quay lại |

Bộ này chỉ bàn về giao diện, không gồm SEO hay kho dữ liệu.

## Cài đặt

```bash
git clone https://github.com/xuongnhuavietnhat/copycat-theme
cd copycat-theme
```

macOS, Linux, Git Bash:

```bash
mkdir -p ~/.claude/skills && cp -r skills/copycat-theme ~/.claude/skills/
```

Windows PowerShell:

```powershell
New-Item -ItemType Directory -Force "$HOME\.claude\skills" | Out-Null
Copy-Item -Recurse -Force skills\copycat-theme "$HOME\.claude\skills\"
```

Mở phiên Claude Code mới rồi gõ `/copycat-theme`. Muốn dùng riêng cho một dự án thì chép vào `.claude/skills/` của dự án đó.

## Cách dùng

```text
/copycat-theme https://trang-mau.example làm giao diện cho website trong thư mục này, mình bán nội thất văn phòng
/copycat-theme phan-tich https://trang-mau.example
/copycat-theme soat http://web.local
/copycat-theme sua menu lớn bị tràn ra ngoài khung
/copycat-theme len-web
```

## Công cụ đo

`copycat.py` chạy riêng được, chỉ cần Python 3.9 trở lên và Chrome.

```bash
cd skills/copycat-theme
python scripts/copycat.py thong-so https://trang-mau.example/
python scripts/copycat.py do http://web.local --trang . danh-muc/ lien-he/ --khung ".container"
python scripts/copycat.py chup http://web.local --trang . danh-muc/ --rong 390 --ra anh-chup
```

Lệnh `do` tìm tràn ngang, ảnh hỏng, nút quá nhỏ, chữ quá nhỏ, chữ thiếu tương phản và khung lệch nhau. Mới chạy thử trên Windows. Trên macOS và Linux nếu không tự tìm thấy Chrome thì đặt biến môi trường `CHROME`.

## Học, không sao chép

Hãy học bố cục, nhịp trang và cách giải quyết nhu cầu của khách. Đừng lấy logo, ảnh, câu chữ, hình vẽ hay mã nguồn của trang mẫu, và đừng làm trang khiến khách nhầm với thương hiệu khác.

## Góp ý

Gặp lỗi giao diện chưa có trong [bảng lỗi](skills/copycat-theme/references/loi-thuong-gap.md), hãy mở issue hoặc gửi pull request với ba thông tin: triệu chứng, nguyên nhân đã xác nhận, cách sửa.

## Giấy phép

[MIT](LICENSE). Bạn được dùng, sửa và chia sẻ lại, kể cả cho mục đích kinh doanh, miễn là giữ dòng bản quyền.
