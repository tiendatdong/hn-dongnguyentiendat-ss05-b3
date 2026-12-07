# PHÂN TÍCH VÀ THIẾT KẾ J&T WAYBILL CHECK CLI

## 1. Input / Output

### Chức năng 1: Kiểm tra mã vận đơn

Input:

- Mã vận đơn người dùng nhập.
- Hoặc 9 chữ số đầu để tính chữ số kiểm tra.

Output:

- Mã hợp lệ.
- Mã sai chữ số kiểm tra.
- Mã sai định dạng.
- Mã đầy đủ gồm JT và 10 chữ số.

### Chức năng 2: Nhận đơn

Input:

- Mã vận đơn.
- Tên người nhận.

Output:

- Nhận đơn thành công.
- Báo lỗi nếu mã sai định dạng.
- Báo lỗi nếu sai chữ số kiểm tra.
- Báo lỗi nếu mã đã tồn tại.
- Báo lỗi nếu thiếu người nhận.

### Chức năng 3: Kiểm tra lô mã

Input:

- Danh sách mã phân cách bằng dấu phẩy.

Output:

- Số mã hợp lệ trên tổng số mã.
- Danh sách mã sai theo thứ tự ban đầu.
- Nếu tất cả hợp lệ thì không in dòng mã sai.

### Chức năng 4: Xem đơn đã nhận

Input:

- Danh sách đơn đã nhận.

Output:

- Mã vận đơn và người nhận.
- Nếu danh sách rỗng thì thông báo chưa có đơn.

### Chức năng 5: Thoát

Input:

- Lựa chọn 5.

Output:

- Cảm ơn quý khách. Hẹn gặp lại!

## 2. Thiết kế đệ quy

### Hàm clean(text)

Trường hợp cơ sở:

- Chuỗi rỗng trả về chuỗi rỗng.

Bước đệ quy:

- Lấy ký tự đầu tiên.
- Chuyển thành chữ hoa.
- Nếu là chữ hoặc số thì giữ lại.
- Nếu là dấu cách hoặc dấu gạch ngang thì bỏ qua.
- Gọi đệ quy với text[1:].

Điều kiện dừng:

- Mỗi lần gọi loại bỏ một ký tự.
- Khi chuỗi rỗng thì dừng.

### Hàm luhn_sum(digits, double)

Trường hợp cơ sở:

- Chuỗi rỗng trả về 0.

Bước đệ quy:

- Lấy chữ số cuối.
- Nếu double là True thì nhân đôi.
- Nếu kết quả lớn hơn 9 thì trừ 9.
- Cộng với kết quả đệ quy của phần còn lại.
- Đảo trạng thái double.

Điều kiện dừng:

- Mỗi lần gọi loại bỏ một chữ số.

### Hàm invalid_codes(codes)

Trường hợp cơ sở:

- Danh sách rỗng trả về [].

Bước đệ quy:

- Kiểm tra mã đầu tiên.
- Nếu sai thì thêm vào kết quả.
- Tiếp tục kiểm tra phần còn lại.

Điều kiện dừng:

- Mỗi lần gọi loại bỏ một mã.

## 3. Chạy tay thuật toán Luhn

luhn_sum("8402193752", False)

| Chữ số | Gấp đôi | Giá trị |
| ------ | ------- | ------- |
| 2      | Không   | 2       |
| 5      | Có      | 1       |
| 7      | Không   | 7       |
| 3      | Có      | 6       |
| 9      | Không   | 9       |
| 1      | Có      | 2       |
| 2      | Không   | 2       |
| 0      | Có      | 0       |
| 4      | Không   | 4       |
| 8      | Có      | 7       |

Tổng = 40.

40 chia hết cho 10 nên mã hợp lệ.

## 4. Độ phức tạp của clean

Mỗi lần gọi text[1:] tạo một chuỗi mới.

Tổng số ký tự phải sao chép:

(n-1) + (n-2) + ... + 1

= n(n-1)/2

= O(n²).

Vì vậy:

- Thời gian: O(n²).
- Tổng lượng bộ nhớ tạo chuỗi: O(n²).
- Độ sâu đệ quy: O(n).

## 5. Luồng chương trình

1. Khởi tạo danh sách đơn bằng make_parcels().
2. Hiển thị menu chính.
3. Nhận lựa chọn.
4. Chọn 1: Mở menu kiểm tra mã.
5. Chọn 2: Nhập mã và người nhận, kiểm tra và nhận đơn.
6. Chọn 3: Nhập lô mã và lọc mã sai.
7. Chọn 4: Hiển thị các đơn đã nhận.
8. Chọn 5: Thoát chương trình.
9. Nếu nhập sai: In thông báo lỗi và quay lại menu.
