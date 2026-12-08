# Phân tích: dọn danh sách đơn Pharmacity

## 1. Input / Output và trường hợp biên

| Chức năng | Input → Output |
|---|---|
| Xem đơn | orders → in từng đơn và tổng số; rỗng → Chưa có đơn nào. |
| Nhận đơn | Mã + tiền → thêm [mã, MOI, tiền]; mã sai → Mã đơn phải có dạng PC và 4 chữ số; tiền không nguyên dương → Số tiền phải là số nguyên dương. Mã được bỏ khoảng trắng và viết hoa. |
| Hủy đơn | Mã → đổi mọi đơn khớp MOI thành HUY; không có đơn chờ/đã hủy → Không có đơn <MÃ> đang chờ. |
| compact | orders → dồn MOI lên đầu, giữ thứ tự; trả (số đơn MOI, số phép gán). |
| Bỏ đơn hủy | orders → giữ thứ tự đơn MOI, bỏ HUY; rỗng/không có HUY → trả 0. |
| Gộp trùng | orders → giữ đơn đầu của mỗi nhóm trùng liền nhau; A,B,A giữ nguyên, rỗng trả 0. |
| Đảo thứ tự | orders → đảo tại chỗ; rỗng hoặc một đơn không lỗi. |
| Menu | Lựa chọn → gọi chức năng; nhập sai báo lỗi và tiếp tục, 5 thì thoát. |

drop_cancelled với 200.000 đơn (100.000 đơn hủy) phải hoàn tất trong 2 giây, còn 100.000 đơn.

## 2. Luồng chương trình

Tạo đơn mẫu → lặp menu → đọc lựa chọn → gọi chức năng tương ứng. Lỗi dữ liệu được báo nhưng không dừng chương trình; chọn 5 thì kết thúc.

## 3. Chạy tay compact

M = MOI, H = HUY; chỉ số ghi là vị trí kế tiếp cho đơn MOI. Đổi chỗ cần 2 phép gán.

| Đọc | Ghi trước bước | Danh sách sau bước (mã rút gọn) | Gán tích lũy |
|---:|---:|---|---:|
| 0 | 0 | 1001M 1002H 1003M 1003M 1004H 1005M 1005M 1005M 1006M | 0 |
| 1 | 1 | 1001M 1002H 1003M 1003M 1004H 1005M 1005M 1005M 1006M | 0 |
| 2 | 1 | 1001M 1003M 1002H 1003M 1004H 1005M 1005M 1005M 1006M | 2 |
| 3 | 2 | 1001M 1003M 1003M 1002H 1004H 1005M 1005M 1005M 1006M | 4 |
| 4 | 3 | 1001M 1003M 1003M 1002H 1004H 1005M 1005M 1005M 1006M | 4 |
| 5 | 3 | 1001M 1003M 1003M 1005M 1004H 1002H 1005M 1005M 1006M | 6 |
| 6 | 4 | 1001M 1003M 1003M 1005M 1005M 1002H 1004H 1005M 1006M | 8 |
| 7 | 5 | 1001M 1003M 1003M 1005M 1005M 1005M 1004H 1002H 1006M | 10 |
| 8 | 6 | 1001M 1003M 1003M 1005M 1005M 1005M 1006M 1002H 1004H | 12 |

Kết quả: 7 đơn MOI giữ nguyên thứ tự, 2 đơn HUY ở cuối; danh sách rỗng trả (0, 0).

## 4. Xóa đơn hủy và độ phức tạp

remove lặp lại phải dịch các phần tử phía sau mỗi lần xóa: xấu nhất O(n^2). Dồn bằng chỉ số đọc/ghi chỉ duyệt một lượt: O(n). del orders[k:] chỉ cắt đuôi sau lượt duyệt; không phải dịch phần tử phía sau nên chấp nhận được.
