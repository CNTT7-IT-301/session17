"""Giá tham chiếu: giá thấp thứ k trong một danh mục của Lazada."""


def kth_cheapest_v1(prices, k):
    """Giải pháp 1: giá thấp thứ k (1 <= k <= len(prices)); không sửa prices."""

    # Nổi bọt toàn bộ bản sao, O(n²) thời gian và O(n) bộ nhớ.
    a = prices.copy()

    for end in range(len(a) - 1, 0, -1):
        for j in range(end):
            if a[j] > a[j + 1]:
                a[j], a[j + 1] = a[j + 1], a[j]

    return a[k - 1]


def kth_cheapest_v2(prices, k):
    """Giải pháp 2: giá thấp thứ k (1 <= k <= len(prices)); không sửa prices."""

    # Chọn k phần tử nhỏ nhất, O(nk) thời gian và O(n) bộ nhớ.
    a = prices.copy()

    for i in range(k):
        best = i

        for j in range(i + 1, len(a)):
            if a[j] < a[best]:
                best = j

        a[i], a[best] = a[best], a[i]

    return a[k - 1]


def reference_line(prices, k):
    """Dòng hiển thị giá tham chiếu, dùng giải pháp đã chọn; kiểm tra dữ liệu trước."""

    # Kiểm tra O(1), sau đó chọn từng phần O(nk), bộ nhớ O(n).
    if not prices:
        return "Không có sản phẩm"

    if not 1 <= k <= len(prices):
        return f"k phải từ 1 đến {len(prices)}"

    return f"Giá thấp thứ {k}: {kth_cheapest_v2(prices, k)} nghìn"


if __name__ == "__main__":
    prices = [259, 99, 149, 389, 129, 99, 459, 75, 199]
    for k in (1, 2, 3, 9):
        print(reference_line(prices, k), "|", kth_cheapest_v1(prices, k), kth_cheapest_v2(prices, k))
    print(reference_line(prices, 0))
    print(reference_line(prices, 10))
    print(reference_line([], 1))
    print("List gốc:", prices)