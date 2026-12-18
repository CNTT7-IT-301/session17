# Phân tích và thiết kế: bảng xếp hạng shop

## 1. Input / Output

| Phương thức | Đầu vào (kiểu dữ liệu) | Trả về khi hợp lệ | Trả về trong các bẫy |
|---|---|---|---|
| `add` | code (str), rating (int hoặc float) | Đã thêm SL101: 4.6 sao | Mã không hợp lệ, điểm không hợp lệ hoặc shop đã có |
| `update` | code (str), rating (int hoặc float) | Đã cập nhật SL105: 3.8 -> 4.95 sao | Điểm không hợp lệ hoặc không có shop |
| `top` | k (int) | Danh sách k shop đứng đầu bảng | k <= 0 trả về [], k lớn hơn số shop thì trả về toàn bộ bảng |
| `rank_of` | code (str) | SL103 đứng thứ 2/4 | Không có shop SL777 nếu mã không tồn tại |

## 2. Thiết kế dữ liệu và hàm so sánh

Sử dụng hai cấu trúc dữ liệu để lưu thông tin shop.

- self.rows là danh sách lưu các cặp (-rating, code) theo thứ tự xếp hạng.
- self.scores là dictionary lưu mã shop và điểm đánh giá để kiểm tra shop đã tồn tại hay chưa.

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

Việc sử dụng dictionary giúp kiểm tra mã shop với độ phức tạp
trung bình O(1).

Sử dụng điểm âm vì khi so sánh hai tuple trong Python,
giá trị nhỏ hơn sẽ đứng trước. Ví dụ -4.9 nhỏ hơn -4.6
nên shop có 4.9 sao sẽ đứng trước shop có 4.6 sao.

Quy tắc so sánh:

- Shop có điểm cao hơn đứng trước.
- Nếu hai shop bằng điểm thì shop có mã nhỏ hơn đứng trước.

Mã giả sử dụng điểm gốc:

```text
FUNCTION compare(a, b):
    IF a.rating > b.rating:
        RETURN True

    IF a.rating == b.rating AND a.code < b.code:
        RETURN True

    RETURN False
```

## 3. Giải thuật update từng bước và lưu đồ

B1. Chuẩn hóa mã shop bằng hàm normalize().

B2. Kiểm tra điểm đánh giá có nằm trong khoảng từ 0 đến 5 hay không.
Nếu không hợp lệ thì trả về thông báo lỗi.

B3. Kiểm tra mã shop có tồn tại trong dictionary hay không.
Nếu không tồn tại thì trả về thông báo không có shop.

B4. Lưu lại điểm đánh giá cũ của shop.

B5. Xóa shop khỏi vị trí cũ trong danh sách.

B6. Tạo thêm một ô ở cuối danh sách bằng append().

B7. So sánh và dịch các phần tử sang phải cho đến khi tìm
được vị trí phù hợp.

B8. Đặt shop vào vị trí mới và cập nhật điểm trong dictionary.

B9. Trả về thông báo cập nhật thành công.

Lưu đồ:

```mermaid
flowchart TD
    A([Bắt đầu]) --> B[Chuẩn hóa mã shop]
    B --> C{Điểm hợp lệ?}
    C -->|Không| D[Thông báo điểm không hợp lệ]
    C -->|Có| E{Shop tồn tại?}
    E -->|Không| F[Thông báo không có shop]
    E -->|Có| G[Lưu điểm cũ]
    G --> H[Xóa shop khỏi vị trí cũ]
    H --> I[Thêm một ô cuối danh sách]
    I --> J{Cần dịch phần tử?}
    J -->|Có| K[Dịch phần tử sang phải]
    K --> J
    J -->|Không| L[Đặt shop vào vị trí mới]
    L --> M[Cập nhật dictionary]
    M --> N[Thông báo thành công]
    N --> O([Kết thúc])
    D --> O
    F --> O
```

Phải bỏ shop khỏi bảng trước khi chèn lại vì nếu giữ vị trí
cũ thì shop có thể xuất hiện hai lần trong bảng xếp hạng.

Việc xóa trước khi chèn giúp giữ nguyên số lượng shop,
tránh trùng mã và đảm bảo bảng luôn đúng thứ tự.

## 4. Chạy tay bảy lệnh add

| Lệnh | Thông báo | Bảng sau lệnh |
|---|---|---|
| add("SL101", 4.6) | Đã thêm SL101: 4.6 sao | SL101(4.6) |
| add("SL102", 4.9) | Đã thêm SL102: 4.9 sao | SL102(4.9), SL101(4.6) |
| add(" sl103 ", 4.6) | Đã thêm SL103: 4.6 sao | SL102(4.9), SL101(4.6), SL103(4.6) |
| add("SL1A4", 4.0) | Mã không hợp lệ: SL1A4 | SL102(4.9), SL101(4.6), SL103(4.6) |
| add("SL104", 5.3) | Điểm không hợp lệ: 5.3 | SL102(4.9), SL101(4.6), SL103(4.6) |
| add("SL101", 3.0) | Shop đã có: SL101 | SL102(4.9), SL101(4.6), SL103(4.6) |
| add("SL105", 3.8) | Đã thêm SL105: 3.8 sao | SL102(4.9), SL101(4.6), SL103(4.6), SL105(3.8) |

## 5. Bộ dữ liệu thử

| Đầu vào | Kết quả mong đợi | Kết quả chạy thật |
|---|---|---|
| add(" sl103 ", 4.6) | Đã thêm SL103: 4.6 sao | Đã thêm SL103: 4.6 sao |
| add("SL1A4", 4.0) | Mã không hợp lệ: SL1A4 | Mã không hợp lệ: SL1A4 |
| add("SL104", 5.3) | Điểm không hợp lệ: 5.3 | Điểm không hợp lệ: 5.3 |
| add("SL101", 3.0) khi SL101 đã có | Shop đã có: SL101 | Shop đã có: SL101 |
| Thêm SL109, SL101, SL105 cùng 4.6 sao | SL101, SL105, SL109 | SL101, SL105, SL109 |
| update("SL105", 4.95) sau bảy lệnh add | SL105 đứng thứ 1/4 | SL105 đứng thứ 1/4 |
| update("SL999", 4.0) | Không có shop SL999 | Không có shop SL999 |
| update("SL101", 7) | Điểm không hợp lệ: 7 | Điểm không hợp lệ: 7 |
| top(0) | [] | [] |
| 1000 shop và 2000 lần cập nhật | Đúng thứ tự và dưới 3 giây | Đạt, khoảng 0.79 giây cho cả ca kiểm thử |

Kết quả kiểm thử bằng pytest trên bản tham khảo là 6/6 test thành công.

## 6. Độ phức tạp

| Phương thức | Thời gian | Bộ nhớ phụ |
|---|---|---|
| add | O(n) | O(1) khấu hao |
| update | O(n) | O(1) khấu hao |
| top | O(1 + min(k,n)) khi k >= 0 | O(min(k,n)) tính cả kết quả |
| rank_of | O(n) | O(1) |

Gọi n là số lượng shop trong bảng xếp hạng.

- add: Kiểm tra mã trùng bằng dictionary trung bình O(1).
  Trong trường hợp xấu nhất phải dịch n phần tử sang phải
  nên thời gian là O(n).

- update: Tìm và xóa shop cũ mất O(n), sau đó chèn lại
  vào vị trí mới mất O(n). Tổng thời gian là O(n).

- top: Chỉ duyệt số phần tử cần lấy. Nếu k lớn hơn n
  thì duyệt toàn bộ n phần tử. Nếu k <= 0 thì mất O(1).

- rank_of: Sử dụng index() để tìm vị trí shop trong danh sách,
  trường hợp xấu nhất phải duyệt hết n phần tử.

Tổng bộ nhớ lưu trữ của danh sách và dictionary là O(n).

Nếu sử dụng Insertion Sort để sắp xếp lại toàn bộ bảng
từ dữ liệu bất kỳ thì trường hợp xấu nhất là O(n²).

Trong trường hợp bảng đã được sắp xếp và chỉ có một shop
thay đổi điểm, Insertion Sort cũng có thể xử lý trong O(n)
do số nghịch thế phát sinh tối đa là n - 1.

Cách xóa và chèn lại shop giúp tập trung xử lý phần tử
vừa thay đổi và giữ bảng đúng thứ tự sau mỗi lần cập nhật.
