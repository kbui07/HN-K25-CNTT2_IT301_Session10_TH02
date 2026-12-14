
# PHÂN TÍCH VÀ THIẾT KẾ: TỔNG ĐÀI MOBIFONE

## 1. Input / Output

| Chức năng | Input | Output khi hợp lệ | Trường hợp lỗi |
|---|---|---|---|
| 1. Xem hàng chờ | Không có | Danh sách cuộc gọi và số lượng đang chờ | Hàng trống: Đang chờ: 0 cuộc gọi |
| 2. Có cuộc gọi đến | Số điện thoại | Cấp mã CG mới và thêm vào cuối hàng | Số sai định dạng hoặc đang chờ |
| 3. Nhận cuộc gọi | Không có | Lấy cuộc gọi đầu hàng để xử lý | Hàng trống: Không có cuộc gọi đang chờ |
| 4. Xem cuộc gọi tiếp theo | Không có | Hiển thị cuộc gọi đầu hàng | Hàng trống: Không có cuộc gọi đang chờ. |
| 5. Thoát | Lựa chọn 5 | Kết thúc chương trình | Không có |

### Các trường hợp dữ liệu sai

- Số điện thoại thiếu hoặc thừa chữ số.
- Số điện thoại không bắt đầu bằng 0.
- Số điện thoại chứa ký tự chữ.
- Số điện thoại đã tồn tại trong hàng chờ.
- Nhận cuộc gọi khi hàng đợi rỗng.
- Nhập lựa chọn menu không nằm trong khoảng 1 đến 5.

Các trường hợp lỗi được thông báo và chương trình tiếp tục chạy.

Số điện thoại đã được nhận và xử lý có thể gọi lại bình thường. Mã cuộc gọi luôn tăng và không sử dụng lại mã cũ.

## 2. Luồng chương trình

### Bước 1: Khởi tạo

- Tạo đối tượng LinkedQueue.
- Thêm 3 cuộc gọi mẫu.
- Cấp mã từ CG001 đến CG003.

### Bước 2: Hiển thị menu

Người dùng chọn một trong 5 chức năng.

### Bước 3: Xử lý chức năng

- Chọn 1: Duyệt các Node để hiển thị danh sách cuộc gọi.
- Chọn 2: Nhập số điện thoại, kiểm tra dữ liệu, kiểm tra trùng và thêm vào cuối hàng.
- Chọn 3: Lấy cuộc gọi đầu hàng bằng dequeue.
- Chọn 4: Xem cuộc gọi đầu hàng bằng peek, không xóa dữ liệu.
- Chọn 5: Kết thúc chương trình.

### Bước 4: Lặp lại

Nếu chưa chọn chức năng 5, chương trình quay lại menu chính.

### Mã giả

BẮT ĐẦU

1. Khởi tạo hàng đợi.
2. Thêm 3 cuộc gọi mẫu.
3. Lặp:
   - Hiển thị menu.
   - Nhập lựa chọn.
   - Nếu chọn 1: Hiển thị hàng chờ.
   - Nếu chọn 2: Nhập và kiểm tra số điện thoại, thêm cuộc gọi.
   - Nếu chọn 3: Nhận cuộc gọi đầu hàng.
   - Nếu chọn 4: Xem cuộc gọi tiếp theo.
   - Nếu chọn 5: Thông báo và kết thúc.
   - Nếu sai: Thông báo lỗi.
4. Quay lại bước 3 nếu chưa thoát.

KẾT THÚC

## 3. Sơ đồ head, tail

Giả sử hàng đợi ban đầu có 3 cuộc gọi:

CG001 -> CG002 -> CG003

### Trạng thái 1: Ban đầu

head -> CG001 -> CG002 -> CG003 <- tail

### Trạng thái 2: Nhận CG001

head -> CG002 -> CG003 <- tail

### Trạng thái 3: Nhận CG002

head -> CG003 <- tail

### Trạng thái 4: Nhận CG003

head = None
tail = None

Hàng đợi đã rỗng, số lượng bằng 0.

### Trạng thái 5: Có cuộc gọi mới CG004

head, tail
     |
     v
   CG004

Lúc này head và tail cùng trỏ đến một Node.

## 4. Big-O và so với list

### Độ phức tạp các phương thức

| Phương thức | Chức năng | Big-O |
|---|---|---|
| enqueue | Thêm cuối hàng | O(1) |
| dequeue | Lấy đầu hàng | O(1) |
| peek | Xem đầu hàng | O(1) |
| is_empty | Kiểm tra rỗng | O(1) |
| size | Lấy số lượng | O(1) |

### Vì sao cần cả head và tail?

- head dùng để xác định cuộc gọi sẽ được nhận tiếp theo.
- tail dùng để xác định vị trí thêm cuộc gọi mới.
- Có cả hai giúp thêm cuối và lấy đầu hàng mà không cần duyệt danh sách.
- Nếu chỉ có head, muốn thêm cuối phải duyệt đến Node cuối cùng.

### Vì sao list.pop(0) không phù hợp?

Khi sử dụng list.pop(0), các phần tử phía sau phải dịch chuyển vị trí sau mỗi lần xóa.

Điều này khiến thao tác có độ phức tạp O(n).

Khi hàng chờ dài, thời gian xử lý tăng lên và ảnh hưởng đến hiệu suất tổng đài.

LinkedQueue sử dụng danh sách liên kết đơn, thêm cuối và lấy đầu đều có độ phức tạp O(1), phù hợp hơn với hệ thống hàng chờ cuộc gọi.
