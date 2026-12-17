# Phân tích và thiết kế: đơn thuốc An Khang

## 1. Input / Output

| Chức năng | Dữ liệu nhập (kiểu) | Kết quả hợp lệ | Thông báo trong các bẫy |
|---|---|---|---|
| parse_items | text: str | list[tuple[str, int]] | Thuốc lặp trong đơn: PARA; Dòng thuốc sai dạng: AMOX 2 (hoặc phần sai) |
| add_order | book: dict, phone_text: str, items_text: str | Mã đơn str; Đã tạo đơn DT0004. | Số điện thoại phải gồm 10 chữ số, bắt đầu bằng 0; lỗi thuốc như trên; không tăng next |
| orders_of | book: dict, phone_text: str | list[str]; Các đơn: DT0001, DT0003 | Khách 0900000000 chưa có đơn; lỗi số điện thoại nếu sai dạng |
| top_medicine | book: dict, phone_text: str | tuple[str, int]; Mua nhiều nhất: VITC (4) | Khách <số> chưa có đơn; lỗi số điện thoại; nếu bằng nhau lấy thuốc xuất hiện trước |
| cancel_order | book: dict, order_text: str | Số điện thoại str; Đã hủy đơn của khách 0912345678. | Không có đơn DT0009; hủy hết thì xóa khóa khách |
| Thoát | lựa chọn str | Đang lưu 3 đơn. Tạm biệt! | Menu sai: Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 4. |

## 2. Luồng chương trình

1. Khởi tạo sổ bằng make_book().
2. In menu, đọc lựa chọn. Tạo đơn: chuẩn hóa số điện thoại, tách thuốc theo dấu phẩy, kiểm tra dạng và số lượng, chuyển mã thuốc sang chữ hoa, dùng set kiểm tra trùng. Sau đó cấp mã, lưu vào orders và dùng by_phone.setdefault(phone, []).append(code).
3. Tra cứu: đọc số điện thoại và menu phụ. Lấy danh sách mã bằng dict.get; nếu chọn thuốc mua nhiều nhất, cộng số lượng bằng dict theo thứ tự xuất hiện rồi dùng max. Khi bằng nhau, max giữ mã đầu tiên.
4. Hủy: chuẩn hóa mã, kiểm tra tồn tại, xóa khỏi orders và danh sách của khách; xóa khóa khách nếu danh sách rỗng.
5. Bắt ValueError và in tiền tố Lỗi: rồi quay lại menu. Chọn 4 thì thoát.

## 3. Hai dict sau từng thao tác

Ký hiệu A = 0912345678, B = 0987654321. D1 = DT0001, D2 = DT0002, D3 = DT0003, D4 = DT0004. Mỗi giá trị trong orders gồm phone và items; dưới đây viết gọn thành (phone, items).

- O0 = {D1: (A, [(PARA,2),(VITC,1)]), D2: (B, [(AMOX,1)]), D3: (A, [(VITC,3)])}
- P0 = {A: [D1,D3], B: [D2]}
- O1 = O0 cộng {D4: (B, [(AMOX,2)])}
- P1 = {A: [D1,D3], B: [D2,D4]}
- O2 = {D2: (B, [(AMOX,1)]), D3: (A, [(VITC,3)]), D4: (B, [(AMOX,2)])}
- P2 = {A: [D3], B: [D2,D4]}

| Thao tác | orders | by_phone | next |
|---|---|---|---|
| Khởi tạo | O0 | P0 | 4 |
| Tra danh sách A | O0 | P0 | 4 |
| Tra thuốc nhiều nhất A | O0 | P0 | 4 |
| Tạo đơn thuốc trùng | O0 | P0 | 4 |
| Tạo đơn AMOX 2 sai dạng | O0 | P0 | 4 |
| Tạo AMOX x2 cho B | O1 | P1 | 5 |
| Tra khách không tồn tại | O1 | P1 | 5 |
| Chọn menu phụ 3 | O1 | P1 | 5 |
| Hủy DT0001 | O2 | P2 | 5 |
| Hủy DT0009 không tồn tại | O2 | P2 | 5 |
| Tra danh sách A | O2 | P2 | 5 |
| Chọn menu 5 | O2 | P2 | 5 |
| Thoát | O2 | P2 | 5 |

## 4. Thời điểm tạo mã đơn; Big-O tra theo khách

Cấp mã sau khi kiểm tra xong giúp đơn lỗi không thay đổi orders, by_phone hoặc next. Hủy đơn không giảm next để tránh tái sử dụng mã.

Gọi N là tổng số đơn, k là số đơn của khách, m là số dòng thuốc của đơn mới, t là tổng dòng thuốc của khách, u là số mã thuốc khác nhau của khách.

| Thao tác | Thời gian trung bình |
|---|---|
| Kiểm tra thuốc bằng set | O(m), nếu độ dài mỗi dòng bị giới hạn; tổng quát theo độ dài chuỗi |
| Tạo đơn | O(m) với giả định trên |
| Tra cứu khóa khách | O(1) |
| orders_of (sao chép list kết quả) | O(k) |
| Tra thuốc nhiều nhất | O(k+t+u) |
| Hủy đơn | O(k), do list.remove |
| Tra bằng list toàn bộ đơn | O(N) |

Với 30.000 đơn và 3.000 khách, mỗi khách trung bình 10 đơn. Duyệt toàn bộ list 3.000 lần cần 90.000.000 lượt xét đơn. Dict chỉ cần 3.000 lần tra khóa và sao chép tổng cộng 30.000 mã đơn. Hai dict cần O(N) bộ nhớ chỉ mục ngoài dữ liệu thuốc.

## 5. Kiểm thử

| Dữ liệu | Kết quả mong đợi |
|---|---|
| PARA x1, para x3 | Thuốc lặp trong đơn: PARA |
| AMOX 2 | Dòng thuốc sai dạng: AMOX 2 |
| PARA x0 hoặc PARA x11 | Lỗi sai dạng |
| P x1 hoặc PA-RA x1 | Lỗi sai dạng |
| PARA x2,,VITC x1 | Lỗi sai dạng tại dòng rỗng |
| Tạo đơn sai rồi tạo đơn đúng | Mã mới DT0004 |
| Hủy DT0001 và DT0003 rồi tra A | Khách 0912345678 chưa có đơn |
| Hủy lại DT0003 | Không có đơn DT0003 |
| 30.000 đơn, 3.000 lần tra | Hoàn thành trong 3 giây |
