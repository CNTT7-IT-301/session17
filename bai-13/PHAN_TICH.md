# Đề xuất và phân tích giải pháp: giá tham chiếu

## 1. Input / Output

| Hàm | Đầu vào (kiểu dữ liệu) | Trả về khi hợp lệ | Trả về trong các bẫy |
|---|---|---|---|
| `kth_cheapest_v1` | prices (list[int]), k (int) | Giá thấp thứ k (int) | Giá trùng vẫn được tính riêng, giữ nguyên danh sách gốc. Hàm yêu cầu k hợp lệ |
| `kth_cheapest_v2` | prices (list[int]), k (int) | Giá thấp thứ k (int) | Giá trùng vẫn được tính riêng, giữ nguyên danh sách gốc. Hàm yêu cầu k hợp lệ |
| `reference_line` | prices (list[int]), k (int) | Giá thấp thứ 3: 99 nghìn | Danh sách rỗng trả về Không có sản phẩm, k không hợp lệ trả về k phải từ 1 đến n |

## 2. Giải pháp 1: ý tưởng, minh họa, giải thuật từng bước

Sử dụng thuật toán Bubble Sort (sắp xếp nổi bọt).

Ý tưởng:

Sao chép danh sách giá sản phẩm sang một danh sách mới
để không làm thay đổi dữ liệu ban đầu.

So sánh hai phần tử liền kề và đổi chỗ nếu phần tử đứng
trước lớn hơn phần tử đứng sau. Sau khi sắp xếp tăng dần,
lấy phần tử tại vị trí k - 1.

Minh họa:

Danh sách ban đầu:

```python
prices = [259, 99, 149, 389, 129, 99, 459, 75, 199]
k = 3
```

Sau khi sắp xếp:

```python
[75, 99, 99, 129, 149, 199, 259, 389, 459]
```

Giá thấp thứ 3 là phần tử có chỉ số 2, bằng 99.

Giải thuật từng bước:

B1. Sao chép danh sách prices bằng prices.copy().

B2. Xác định số lượng phần tử n.

B3. Duyệt các phần tử từ đầu đến cuối phần chưa sắp xếp.

B4. So sánh hai phần tử a[j] và a[j + 1].

B5. Nếu a[j] lớn hơn a[j + 1] thì đổi chỗ hai phần tử.

B6. Sau mỗi lượt, phần tử lớn nhất của đoạn đang xét
được đưa về cuối đoạn.

B7. Giảm phạm vi duyệt và tiếp tục cho đến khi hoàn thành
n - 1 lượt.

B8. Trả về phần tử a[k - 1].

## 3. Giải pháp 2: ý tưởng, minh họa, giải thuật từng bước

Sử dụng thuật toán Selection Sort từng phần
(sắp xếp chọn từng phần).

Ý tưởng:

Tìm phần tử nhỏ nhất trong đoạn danh sách chưa xử lý
và đưa phần tử đó về đầu đoạn.

Thực hiện k lượt để tìm được k phần tử nhỏ nhất.
Sau đó trả về phần tử tại vị trí k - 1.

Minh họa:

Danh sách ban đầu:

```python
prices = [259, 99, 149, 389, 129, 99, 459, 75, 199]
k = 3
```

Sau lượt 1:

```python
[75, 99, 149, 389, 129, 99, 459, 259, 199]
```

Sau lượt 2:

```python
[75, 99, 149, 389, 129, 99, 459, 259, 199]
```

Sau lượt 3:

```python
[75, 99, 99, 389, 129, 149, 459, 259, 199]
```

Giá thấp thứ 3 là 99.

Giải thuật từng bước:

B1. Sao chép danh sách prices bằng prices.copy().

B2. Duyệt i từ 0 đến k - 1.

B3. Gán best = i để lưu vị trí phần tử nhỏ nhất hiện tại.

B4. Duyệt j từ i + 1 đến cuối danh sách.

B5. Nếu a[j] nhỏ hơn a[best] thì cập nhật best = j.

B6. Sau khi duyệt xong, đổi chỗ a[i] và a[best].

B7. Lặp lại cho đến khi thực hiện đủ k lượt.

B8. Trả về phần tử a[k - 1].

## 4. Số phép so sánh và số đo

Gọi n là số lượng sản phẩm và k là thứ hạng cần tìm.

Chỉ đếm các phép so sánh giữa hai giá sản phẩm.

Giải pháp 1:

Lượt đầu thực hiện n - 1 phép so sánh.
Lượt tiếp theo thực hiện n - 2 phép so sánh.
Lượt cuối thực hiện 1 phép so sánh.

Công thức:

C1 = (n - 1) + (n - 2) + ... + 1

C1 = n(n - 1) / 2

Giải pháp 2:

Thuật toán thực hiện k lượt.

Công thức:

C2 = (n - 1) + (n - 2) + ... + (n - k)

C2 = kn - k(k + 1) / 2

Với k = 3:

C2 = 3n - 6

Sử dụng dữ liệu ngẫu nhiên với hạt giống cố định là 42.
Dùng biến đếm để kiểm tra số phép so sánh và sử dụng
thư viện timeit để đo thời gian chạy riêng.

| n | Giải pháp 1 (đếm) | Giải pháp 2 (đếm) | Giải pháp 1 (ms) | Giải pháp 2 (ms) |
|---|---|---|---|---|
| 1.000 | 499500 | 2994 | 128.110 | 0.385 |
| 2.000 | 1999000 | 5994 | 794.911 | 0.421 |
| 4.000 | 7998000 | 11994 | 2000.991 | 1.576 |

Phiên bản Python, máy đo:

- Python 3.14.5.
- Hệ điều hành Windows.
- CPU Intel64 Family 6 Model 186 Stepping 2.
- Thư viện đo thời gian timeit.
- Giá trị k = 3.
- Số lần đo thời gian cho mỗi trường hợp là 1.

Số phép so sánh thực tế trùng với kết quả tính bằng công thức.
Thời gian chạy có thể thay đổi tùy theo cấu hình và tải của máy.

## 5. So sánh theo 5 tiêu chí

| Tiêu chí | Giải pháp 1 | Giải pháp 2 |
|---|---|---|
| Thời gian (Big-O) | O(n²) | O(nk), khi k cố định là O(n) |
| Bộ nhớ phụ (Big-O) | O(n) do sao chép danh sách | O(n) do sao chép danh sách |
| Kết quả đo | 2000.991 ms với n = 4000 | 1.576 ms với n = 4000 |
| Dễ đọc, dễ bảo trì | Dễ hiểu vì chỉ so sánh và đổi chỗ hai phần tử liền kề | Dễ hiểu nhưng cần quản lý vị trí phần tử nhỏ nhất |
| Phù hợp bối cảnh | Thấp khi k nhỏ vì phải sắp xếp toàn bộ danh sách | Cao khi k nhỏ vì chỉ cần thực hiện k lượt |

## 6. Lựa chọn và lý do

Chọn giải pháp 2 là Selection Sort từng phần để sử dụng
trong hàm reference_line().

Lý do:

- Bài toán chỉ cần tìm giá thấp thứ k.
- Chỉ cần thực hiện k lượt tìm phần tử nhỏ nhất.
- Số phép so sánh ít hơn khi k nhỏ.
- Thời gian thực hiện nhanh hơn theo kết quả đo.
- Không làm thay đổi danh sách giá ban đầu.

Ví dụ với n = 4000 và k = 3:

- Giải pháp 1 thực hiện 7998000 phép so sánh.
- Giải pháp 2 thực hiện 11994 phép so sánh.

Khi kiểm thử với 5000 sản phẩm và gọi hàm reference_line()
100 lần liên tiếp với k = 3, ca kiểm thử của bản tham khảo
hoàn thành trong khoảng 0.20 giây, đạt yêu cầu dưới 2 giây.

Giải pháp 2 sẽ không còn hiệu quả khi k gần bằng n vì
số phép so sánh tăng lên gần n(n - 1) / 2 và độ phức tạp
thời gian trở thành O(n²).

Nếu cần tìm nhiều giá trị k khác nhau trên cùng một
danh sách không thay đổi, có thể sắp xếp một bản sao
một lần rồi truy cập từng vị trí với độ phức tạp O(1).

Khi dữ liệu giá thay đổi thì cần cập nhật lại bản sao.

## 7. Chạy tay (k = 3)

Danh sách ban đầu:

```python
[259, 99, 149, 389, 129, 99, 459, 75, 199]
```

Giải pháp 1 - Bubble Sort:

| Lượt | Danh sách sau mỗi lượt | Số phép so sánh |
|---|---|---|
| 1 | 99, 149, 259, 129, 99, 389, 75, 199, 459 | 8 |
| 2 | 99, 149, 129, 99, 259, 75, 199, 389, 459 | 7 |
| 3 | 99, 129, 99, 149, 75, 199, 259, 389, 459 | 6 |
| 4 | 99, 99, 129, 75, 149, 199, 259, 389, 459 | 5 |
| 5 | 99, 99, 75, 129, 149, 199, 259, 389, 459 | 4 |
| 6 | 99, 75, 99, 129, 149, 199, 259, 389, 459 | 3 |
| 7 | 75, 99, 99, 129, 149, 199, 259, 389, 459 | 2 |
| 8 | 75, 99, 99, 129, 149, 199, 259, 389, 459 | 1 |

Tổng số phép so sánh:

8 + 7 + 6 + 5 + 4 + 3 + 2 + 1 = 36.

Kết quả trả về:

a[k - 1] = a[2] = 99.

Giải pháp 2 - Selection Sort từng phần:

| Lượt | Danh sách sau mỗi lượt | Số phép so sánh |
|---|---|---|
| 1 | 75, 99, 149, 389, 129, 99, 459, 259, 199 | 8 |
| 2 | 75, 99, 149, 389, 129, 99, 459, 259, 199 | 7 |
| 3 | 75, 99, 99, 389, 129, 149, 459, 259, 199 | 6 |

Tổng số phép so sánh:

8 + 7 + 6 = 21.

Kết quả trả về:

a[k - 1] = a[2] = 99.

Cả hai giải pháp đều tìm được giá thấp thứ 3 là 99 nghìn.
Giải pháp 2 thực hiện ít hơn 15 phép so sánh trong ví dụ này.
