# Bài 13 - Giá tham chiếu thấp thứ k

## 1. Phân tích Input/Output

### 1.1. Hàm kth_cheapest_v1(prices, k)

Input:

- prices (list[int]): Danh sách giá sản phẩm.
- k (int): Thứ hạng giá cần tìm.
- Điều kiện: 1 <= k <= len(prices).

Output:

- Một số nguyên là giá thấp thứ k.
- Những sản phẩm có giá giống nhau vẫn được tính riêng.
- Danh sách ban đầu được giữ nguyên.

Ví dụ:

```python
prices = [259, 99, 149, 389, 129, 99, 459, 75, 199]
k = 3
```

Kết quả trả về là 99.

### 1.2. Hàm kth_cheapest_v2(prices, k)

Input:

- prices (list[int]): Danh sách giá sản phẩm.
- k (int): Thứ hạng giá cần tìm.
- Điều kiện: 1 <= k <= len(prices).

Output:

- Giá thấp thứ k.
- Không làm thay đổi danh sách ban đầu.
- Kết quả giống hàm kth_cheapest_v1.

### 1.3. Hàm reference_line(prices, k)

Input:

- prices (list[int]): Danh sách giá sản phẩm.
- k (int): Thứ hạng cần tìm.

Output:

- Nếu danh sách rỗng: Không có sản phẩm.
- Nếu k nằm ngoài phạm vi: k phải từ 1 đến n.
- Nếu hợp lệ: Giá thấp thứ 3: 99 nghìn.

Hàm kiểm tra danh sách rỗng trước khi kiểm tra k.

### 1.4. Các trường hợp đặc biệt

| Trường hợp | Cách xử lý |
|---|---|
| Giá trùng nhau | Vẫn tính từng sản phẩm |
| k <= 0 | Thông báo k không hợp lệ |
| k lớn hơn số sản phẩm | Thông báo k không hợp lệ |
| Danh sách rỗng | Trả về Không có sản phẩm |
| Giữ nguyên dữ liệu | Sử dụng prices.copy() |
| Dữ liệu lớn | Dùng giải pháp 2 khi k nhỏ |

## 2. Đề xuất hai giải pháp

### 2.1. Giải pháp 1 - Bubble Sort

#### Ý tưởng

Sao chép danh sách giá sản phẩm sang một danh sách mới.

So sánh hai phần tử liền kề và đổi chỗ nếu phần tử đứng
trước lớn hơn phần tử đứng sau.

Sau khi sắp xếp tăng dần, lấy phần tử tại vị trí k - 1.

#### Các bước thực hiện

B1. Sao chép danh sách prices.

B2. Xác định số lượng phần tử n.

B3. Duyệt các phần tử liền kề trong đoạn chưa sắp xếp.

B4. Nếu phần tử trước lớn hơn phần tử sau thì đổi chỗ.

B5. Sau mỗi lượt, giảm phạm vi duyệt đi một phần tử.

B6. Lặp lại cho đến khi danh sách được sắp xếp.

B7. Trả về a[k - 1].

#### Mã giả

```text
a = copy(prices)

FOR end FROM n - 1 DOWN TO 1:
    FOR j FROM 0 TO end - 1:
        IF a[j] > a[j + 1]:
            SWAP a[j], a[j + 1]

RETURN a[k - 1]
```

### 2.2. Giải pháp 2 - Selection Sort từng phần

#### Ý tưởng

Tìm phần tử nhỏ nhất trong phần danh sách chưa xử lý
và đưa nó về đầu đoạn đó.

Thực hiện k lượt để tìm được k phần tử nhỏ nhất.
Sau đó lấy phần tử tại vị trí k - 1.

#### Các bước thực hiện

B1. Sao chép danh sách prices.

B2. Duyệt i từ 0 đến k - 1.

B3. Gán best = i.

B4. Duyệt j từ i + 1 đến cuối danh sách.

B5. Nếu a[j] nhỏ hơn a[best] thì cập nhật best = j.

B6. Đổi chỗ a[i] và a[best].

B7. Lặp lại cho đến khi thực hiện đủ k lượt.

B8. Trả về a[k - 1].

#### Mã giả

```text
a = copy(prices)

FOR i FROM 0 TO k - 1:
    best = i

    FOR j FROM i + 1 TO n - 1:
        IF a[j] < a[best]:
            best = j

    SWAP a[i], a[best]

RETURN a[k - 1]
```

## 3. Chạy tay với k = 3

Danh sách ban đầu:

```python
[259, 99, 149, 389, 129, 99, 459, 75, 199]
```

### 3.1. Bubble Sort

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

Kết quả:

a[3 - 1] = a[2] = 99.

### 3.2. Selection Sort từng phần

| Lượt | Danh sách sau mỗi lượt | Số phép so sánh |
|---|---|---|
| 1 | 75, 99, 149, 389, 129, 99, 459, 259, 199 | 8 |
| 2 | 75, 99, 149, 389, 129, 99, 459, 259, 199 | 7 |
| 3 | 75, 99, 99, 389, 129, 149, 459, 259, 199 | 6 |

Tổng số phép so sánh:

8 + 7 + 6 = 21.

Kết quả:

a[3 - 1] = a[2] = 99.

Cả hai giải pháp đều cho kết quả bằng 99.

## 4. Đếm số phép so sánh

Gọi n là số phần tử của danh sách.
Gọi k là thứ hạng cần tìm.

Chỉ tính các phép so sánh giữa hai giá sản phẩm.

### 4.1. Bubble Sort

Lượt đầu tiên thực hiện n - 1 phép so sánh.

Lượt thứ hai thực hiện n - 2 phép so sánh.

Lượt cuối thực hiện 1 phép so sánh.

Công thức:

C1 = (n - 1) + (n - 2) + ... + 1

C1 = n(n - 1) / 2

Độ phức tạp thời gian: O(n²).

Độ phức tạp bộ nhớ phụ: O(n) do sao chép danh sách.

### 4.2. Selection Sort từng phần

Thuật toán chỉ thực hiện k lượt.

Công thức:

C2 = (n - 1) + (n - 2) + ... + (n - k)

C2 = kn - k(k + 1) / 2

Với k = 3:

C2 = 3n - 6

Độ phức tạp thời gian: O(nk).

Khi k cố định, độ phức tạp là O(n).

Độ phức tạp bộ nhớ phụ: O(n) do sao chép danh sách.

## 5. Kết quả đo thực tế

Môi trường đo của bản tham khảo:

- Python 3.14.5.
- Hệ điều hành Windows.
- CPU Intel64 Family 6 Model 186 Stepping 2.
- Hạt giống ngẫu nhiên 42.
- k = 3.
- Sử dụng thư viện timeit.
- Mỗi phép đo thời gian thực hiện một lần.

### 5.1. Số phép so sánh

| n | Bubble Sort lý thuyết | Bubble Sort thực tế | Selection lý thuyết | Selection thực tế |
|---|---|---|---|---|
| 1000 | 499500 | 499500 | 2994 | 2994 |
| 2000 | 1999000 | 1999000 | 5994 | 5994 |
| 4000 | 7998000 | 7998000 | 11994 | 11994 |

Số phép so sánh thực tế trùng với công thức đã tính.

### 5.2. Thời gian chạy

Đơn vị tính là giây.

| Số phần tử | Bubble Sort | Selection Sort từng phần |
|---|---|---|
| 1000 | 0.128110 | 0.000385 |
| 2000 | 0.794911 | 0.000421 |
| 4000 | 2.000991 | 0.001576 |

Thời gian có thể thay đổi tùy cấu hình máy và tải hệ thống.

## 6. So sánh hai giải pháp

| Tiêu chí | Bubble Sort | Selection Sort từng phần |
|---|---|---|
| Thời gian | O(n²) | O(nk) |
| Bộ nhớ phụ | O(n) | O(n) |
| Kết quả đo với n = 4000 | 2.000991 giây | 0.001576 giây |
| Dễ đọc và bảo trì | Dễ hiểu, đổi chỗ hai phần tử liền kề | Cần theo dõi vị trí phần tử nhỏ nhất |
| Phù hợp khi k nhỏ | Thấp vì phải xếp toàn bộ danh sách | Cao vì chỉ cần k lượt |

## 7. Lựa chọn giải pháp

Chọn Selection Sort từng phần để sử dụng trong
hàm reference_line().

Lý do:

- Chỉ cần tìm giá thấp thứ k.
- Không cần sắp xếp toàn bộ danh sách.
- Số phép so sánh thấp khi k nhỏ.
- Thời gian chạy nhanh hơn trong các lần đo.
- Giữ nguyên danh sách dữ liệu ban đầu.

Với 5000 sản phẩm và 100 lần gọi reference_line(prices, 3),
ca kiểm thử của bản tham khảo hoàn thành trong khoảng
0.20 giây, đạt yêu cầu dưới 2 giây.

### Khi nào giải pháp này không còn tốt?

Khi k gần bằng n, số phép so sánh sẽ tăng lên gần
n(n - 1) / 2 và độ phức tạp trở thành O(n²).

Nếu cần tìm nhiều giá trị k trên cùng một danh sách
không thay đổi, có thể sắp xếp một bản sao trước rồi
truy cập từng vị trí trong O(1).

Khi giá sản phẩm thay đổi, cần cập nhật lại bản sao.

## 8. Kết luận

Cả hai giải pháp đều tìm được giá thấp thứ k và giữ
nguyên danh sách ban đầu.

Selection Sort từng phần phù hợp hơn với yêu cầu tìm
giá tham chiếu khi k nhỏ và số lượng sản phẩm lớn.

Kết quả kiểm thử của bản tham khảo: 8/8 test thành công.