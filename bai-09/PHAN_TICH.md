# Bài 09 - Bảng xếp hạng shop

## 1. Phân tích Input/Output

### 1.1. Phương thức add(code, rating)

Input:

- code (str): Mã shop.
- rating (int hoặc float): Điểm đánh giá từ 0 đến 5.

Output:

- Thêm thành công: Đã thêm SL101: 4.6 sao.
- Mã sai định dạng: Mã không hợp lệ: SL1A4.
- Điểm ngoài khoảng: Điểm không hợp lệ: 5.3.
- Mã đã tồn tại: Shop đã có: SL101.

Thứ tự kiểm tra lần lượt là mã shop, điểm đánh giá và mã trùng.

### 1.2. Phương thức update(code, rating)

Input:

- code (str): Mã shop cần cập nhật.
- rating (int hoặc float): Điểm đánh giá mới.

Output:

- Thành công: Đã cập nhật SL105: 3.8 -> 4.95 sao.
- Điểm không hợp lệ: Điểm không hợp lệ: 7.
- Shop không tồn tại: Không có shop SL999.

Nếu cập nhật thất bại thì bảng xếp hạng giữ nguyên.

### 1.3. Phương thức top(k)

Input:

- k (int): Số lượng shop cần lấy.

Output:

- Danh sách các chuỗi chứa thứ hạng, mã shop và điểm.
- Nếu k <= 0 thì trả về [].
- Nếu k lớn hơn số lượng shop thì trả về toàn bộ bảng.
- Nếu bảng rỗng thì trả về [].

### 1.4. Phương thức rank_of(code)

Input:

- code (str): Mã shop cần tìm.

Output:

- Nếu tìm thấy: SL103 đứng thứ 2/4.
- Nếu không tìm thấy: Không có shop SL777.

## 2. Thiết kế cấu trúc dữ liệu

Sử dụng hai cấu trúc dữ liệu.

- self.rows là danh sách lưu bảng xếp hạng.
- self.scores là dictionary lưu mã shop và điểm đánh giá.

Ví dụ:

```python
self.rows = [
    (-4.9, "SL102"),
    (-4.6, "SL101"),
    (-4.6, "SL103")
]

self.scores = {
    "SL101": 4.6,
    "SL102": 4.9,
    "SL103": 4.6
}
```

Dictionary giúp kiểm tra mã shop đã tồn tại với độ phức tạp
trung bình O(1).

Danh sách lưu điểm dưới dạng số âm để shop có điểm cao
được xếp trước.

### Quy tắc so sánh

Shop A đứng trước shop B khi:

- Điểm của A lớn hơn điểm của B.
- Nếu hai shop bằng điểm thì mã A nhỏ hơn mã B.

Mã giả:

```text
COMPARE(a, b):
    IF a.rating > b.rating:
        RETURN True

    IF a.rating == b.rating AND a.code < b.code:
        RETURN True

    RETURN False
```

## 3. Giải thuật update

B1. Chuẩn hóa mã shop bằng normalize().

B2. Kiểm tra điểm đánh giá có thuộc đoạn [0, 5] hay không.

B3. Kiểm tra mã shop có tồn tại trong dictionary hay không.

B4. Lưu lại điểm đánh giá cũ.

B5. Xóa shop khỏi vị trí cũ trong bảng xếp hạng.

B6. Tạo thêm một ô ở cuối danh sách.

B7. Dịch các phần tử sang phải để tìm vị trí phù hợp.

B8. Đưa shop vào vị trí mới và cập nhật dictionary.

B9. Trả về thông báo cập nhật thành công.

### Lưu đồ

```mermaid
flowchart TD
    A([Bắt đầu]) --> B[Chuẩn hóa mã]
    B --> C{Điểm hợp lệ?}
    C -->|Không| D[Báo lỗi điểm]
    C -->|Có| E{Shop tồn tại?}
    E -->|Không| F[Báo không có shop]
    E -->|Có| G[Lưu điểm cũ]
    G --> H[Xóa shop khỏi vị trí cũ]
    H --> I[Tạo thêm ô cuối]
    I --> J{Cần dịch phần tử?}
    J -->|Có| K[Dịch sang phải]
    K --> J
    J -->|Không| L[Chèn shop vào vị trí mới]
    L --> M[Cập nhật dictionary]
    M --> N[Thông báo thành công]
    N --> O([Kết thúc])
    D --> O
    F --> O
```

### Vì sao phải xóa shop trước khi chèn lại?

Nếu không xóa vị trí cũ thì một shop có thể xuất hiện
hai lần trong bảng xếp hạng.

Việc xóa shop trước giúp giữ nguyên số lượng shop và
đảm bảo mỗi mã chỉ xuất hiện một lần.

## 4. Chạy tay 7 lệnh add

| Lần | Mã shop | Điểm | Kết quả | Thứ tự bảng |
|---|---|---|---|---|
| 1 | SL101 | 4.6 | Thành công | SL101 |
| 2 | SL102 | 4.9 | Thành công | SL102, SL101 |
| 3 | " sl103 " | 4.6 | Thành công | SL102, SL101, SL103 |
| 4 | SL1A4 | 4.0 | Sai mã | SL102, SL101, SL103 |
| 5 | SL104 | 5.3 | Sai điểm | SL102, SL101, SL103 |
| 6 | SL101 | 3.0 | Trùng mã | SL102, SL101, SL103 |
| 7 | SL105 | 3.8 | Thành công | SL102, SL101, SL103, SL105 |

Bảng xếp hạng sau khi thêm:

| Hạng | Mã shop | Điểm |
|---|---|---|
| 1 | SL102 | 4.9 |
| 2 | SL101 | 4.6 |
| 3 | SL103 | 4.6 |
| 4 | SL105 | 3.8 |

Sau khi cập nhật SL105 thành 4.95 sao:

| Hạng | Mã shop | Điểm |
|---|---|---|
| 1 | SL105 | 4.95 |
| 2 | SL102 | 4.9 |
| 3 | SL101 | 4.6 |
| 4 | SL103 | 4.6 |

## 5. Bộ dữ liệu kiểm thử

| STT | Đầu vào | Mong đợi | Kết quả thực tế |
|---|---|---|---|
| 1 | add(" sl103 ", 4.6) | Chuẩn hóa SL103 | Đã thêm SL103: 4.6 sao |
| 2 | add("SL1A4", 4.0) | Từ chối mã | Mã không hợp lệ: SL1A4 |
| 3 | add("SL104", 5.3) | Từ chối điểm | Điểm không hợp lệ: 5.3 |
| 4 | Thêm lại SL101 | Từ chối trùng | Shop đã có: SL101 |
| 5 | SL109, SL101, SL105 cùng 4.6 | SL101, SL105, SL109 | SL101, SL105, SL109 |
| 6 | update("SL105", 4.95) | Lên đầu bảng | SL105 đứng thứ 1/4 |
| 7 | top(0) | [] | [] |
| 8 | update("SL999", 4.0) | Không tìm thấy | Không có shop SL999 |
| 9 | 1000 shop và 2000 cập nhật | Dưới 3 giây | Đạt, khoảng 0.79 giây cho cả ca test |

Kết quả pytest của bản tham khảo: 6/6 test thành công.

## 6. Độ phức tạp thuật toán

Gọi n là số lượng shop và m là số lượng shop thực tế trả về.

| Phương thức | Thời gian xấu nhất | Bộ nhớ phụ | Giải thích |
|---|---|---|---|
| add | O(n) | O(1) khấu hao | Dịch tối đa n phần tử |
| update | O(n) | O(1) khấu hao | Xóa và chèn lại shop |
| top | O(1 + m) | O(m) tính cả kết quả | Duyệt các shop cần lấy |
| rank_of | O(n) | O(1) | Tìm vị trí shop trong danh sách |

Tổng bộ nhớ lưu trữ của danh sách và dictionary là O(n).

### So sánh với Insertion Sort

Insertion Sort có độ phức tạp O(n²) trong trường hợp
xấu nhất với dữ liệu bất kỳ.

Khi bảng đã được sắp xếp và chỉ có một shop thay đổi điểm,
chạy lại Insertion Sort có thể thực hiện trong O(n) vì chỉ
có tối đa n - 1 nghịch thế.

Cách xóa và chèn lại shop cũng có độ phức tạp O(n),
đồng thời tập trung xử lý shop vừa thay đổi mà không cần
thực hiện lại tất cả các lượt sắp xếp.

## 7. Kết luận

Chương trình sử dụng danh sách kết hợp dictionary để quản
lý bảng xếp hạng.

Việc chèn shop vào đúng vị trí giúp bảng luôn giữ đúng
thứ tự và xử lý được các trường hợp trùng điểm, trùng mã,
điểm không hợp lệ và thay đổi thứ hạng.