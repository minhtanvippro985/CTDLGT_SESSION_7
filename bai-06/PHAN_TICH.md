# Phân tích: SSI Price Lab CLI

## 1. Input / Output

| Chức năng | Input → Output và trường hợp biên |
|---|---|
| Thêm giá | Chuỗi số → thêm giá nguyên từ 1.000 đến 10.000.000; sai báo lỗi. |
| recent_average(prices, k) | k nguyên dương → tối đa k giá mới nhất và trung bình làm tròn xuống. k lớn hơn số phiên thì lấy tất cả; danh sách rỗng trả ([], None). |
| best_trade(prices) | Trả (phiên mua, phiên bán, lãi) lớn nhất; bán phải sau mua. Không có lãi trả None; hòa lãi chọn bán sớm nhất rồi mua sớm nhất. |
| benchmark(sizes) | Trả từng cỡ dữ liệu, thời gian best_trade (ms) và sys.getsizeof(list). |
| Menu | Lựa chọn 1–5 gọi chức năng; dữ liệu sai báo lỗi và tiếp tục; 5 thì thoát. |

## 2. Luồng chương trình

Tạo giá mẫu → lặp menu → đọc lựa chọn → kiểm tra dữ liệu → gọi hàm tương ứng → in kết quả/lỗi → quay lại menu; chọn 5 để thoát.

## 3. Mã giả best_trade

text
nếu có dưới 2 giá: trả None
ghi nhớ giá thấp nhất và phiên của nó; lãi tốt nhất = 0
duyệt từng phiên từ phiên 2:
    tính lãi nếu bán ở phiên này
    nếu lãi lớn hơn tốt nhất: lưu lãi và phiên mua/bán
    nếu giá thấp hơn mức thấp nhất: cập nhật mức thấp nhất
nếu lãi tốt nhất = 0: trả None; ngược lại trả kết quả


## 4. Chạy tay trên 10 phiên mẫu

| Phiên | Giá | Thấp nhất đến phiên này | Lãi tốt nhất |
|---:|---:|---:|---:|
| 1 | 97.500 | 97.500 | — |
| 2 | 98.200 | 97.500 | 700 |
| 3 | 96.800 | 96.800 | 700 |
| 4 | 95.400 | 95.400 | 700 |
| 5 | 99.100 | 95.400 | 3.700 |
| 6 | 101.300 | 95.400 | 5.900 |
| 7 | 100.200 | 95.400 | 5.900 |
| 8 | 102.800 | 95.400 | 7.400 |
| 9 | 101.900 | 95.400 | 7.400 |
| 10 | 103.500 | 95.400 | 8.100 |

Kết quả: mua phiên 4, bán phiên 10; lãi 8.100đ/cổ phiếu.

## 5. Độ phức tạp

| Cách | Số phép so sánh | Độ phức tạp | Ước tính 500.000 phiên |
|---|---:|---|---|
| Thử mọi cặp | n(n-1)/2 ≈ 125 tỷ | O(n²) | Nếu 50.000 phiên mất T giây thì 500.000 phiên khoảng 100T; không phù hợp. |
| Một lượt | Khoảng 2n | O(n), bộ nhớ phụ O(1) | Khoảng 10T; bài kiểm tra xác nhận chạy dưới 1 giây. |

## 6. Benchmark

Ví dụ số liệu trong đề (Python 3.10; thay bằng kết quả chức năng 4 trên máy mình):

| n | best_trade (ms) | getsizeof (byte) |
|---:|---:|---:|
| 50.000 | 3.74 | 444.376 |
| 100.000 | 7.56 (x2.0) | 800.984 |
| 200.000 | 14.96 (x2.0) | 1.624.056 |

sys.getsizeof(list) tính kích thước list, không tính bộ nhớ các số nguyên bên trong.
