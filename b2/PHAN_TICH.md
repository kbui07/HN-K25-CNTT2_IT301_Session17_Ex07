
# PHÂN TÍCH LỖI: Ô "CHUYẾN RẺ NHẤT"

## 1. Cây chia và các lần trộn của mã hiện tại

Danh sách ban đầu theo thứ tự giờ:

| Mã chuyến | Giờ | Giá |
|---|---|---:|
| FT101 | 05:30 | 250 |
| FT108 | 06:30 | 290 |
| FT102 | 07:00 | 310 |
| FT103 | 09:15 | 250 |
| FT110 | 10:00 | 275 |
| FT105 | 13:00 | 290 |

Merge sort chia danh sách thành hai nửa, sau đó tiếp tục chia đến khi mỗi phần chỉ còn một phần tử.

### Cây chia

```text
                         6 chuyến
                       /          \
                  3 chuyến       3 chuyến
                 /      \       /       \
              FT101   FT108   FT103    FT110
                      FT102            FT105
```

### Các lần trộn của mã hiện tại

Lần trộn 1:

- FT101 (250) và FT108 (290).
- 250 nhỏ hơn 290 nên lấy FT101 trước.

Kết quả: FT101 → FT108.

Lần trộn 2:

- FT101 → FT108 (250, 290) trộn với FT102 (310).
- Lấy FT101, tiếp theo FT108, cuối cùng FT102.

Kết quả nửa trái: FT101 → FT108 → FT102.

Lần trộn 3:

- FT103 (250) và FT110 (275).
- Lấy FT103 trước.

Kết quả: FT103 → FT110.

Lần trộn 4:

- FT103 → FT110 (250, 275) trộn với FT105 (290).
- Lấy FT103, FT110 rồi FT105.

Kết quả nửa phải: FT103 → FT110 → FT105.

Lần trộn cuối:

Trộn hai nửa:

- Nửa trái: FT101 (250), FT108 (290), FT102 (310).
- Nửa phải: FT103 (250), FT110 (275), FT105 (290).

Do mã cũ sử dụng dấu `<`, khi hai giá bằng nhau, chương trình lấy phần tử bên phải trước.

Kết quả cuối của mã cũ:

FT103 → FT101 → FT110 → FT105 → FT108 → FT102.

## 2. Lần trộn đưa FT103 lên trước FT101

Lỗi xảy ra ở lần trộn cuối cùng.

Hai phần tử đang được so sánh:

- FT101 có giá 250.
- FT103 có giá 250.

Mã cũ thực hiện:

```python
if key(left[i]) < key(right[j]):
```

Vì 250 không nhỏ hơn 250 nên điều kiện sai. Chương trình chạy nhánh else và lấy FT103 ở bên phải trước.

Do đó FT103 (09:15) đứng trước FT101 (05:30), mặc dù FT101 có giờ sớm hơn.

Ngoài ra, FT105 và FT108 cũng có cùng giá 290. Khi so sánh hai chuyến này, mã cũ tiếp tục lấy FT105 bên phải trước FT108 bên trái.

## 3. Tính ổn định và dấu so sánh

Tính ổn định của thuật toán sắp xếp có nghĩa là:

Nếu hai phần tử có khóa bằng nhau, thứ tự tương đối ban đầu của chúng phải được giữ nguyên sau khi sắp xếp.

Trong bài này, danh sách ban đầu đã được sắp xếp theo giờ khởi hành. Vì vậy, các chuyến cùng giá cần giữ thứ tự giờ ban đầu.

Trong vòng trộn, khi hai khóa bằng nhau phải ưu tiên phần tử bên trái vì nửa trái chứa các phần tử đứng trước trong danh sách ban đầu.

Mã cũ:

```python
if key(left[i]) < key(right[j]):
```

Mã đúng:

```python
if key(left[i]) <= key(right[j]):
```

Dấu `<=` giúp lấy phần tử bên trái khi hai khóa bằng nhau. Đây là điều kiện quan trọng để vòng trộn giữ được tính ổn định.

## 4. Vì sao lỗi không lộ ra khi giá khác nhau?

Nếu tất cả chuyến đều có giá khác nhau thì không có hai khóa bằng nhau.

Khi đó, phép so sánh `<` luôn xác định được phần tử có giá nhỏ hơn để lấy trước.

Vì không xảy ra trường hợp bằng nhau nên nhánh else không lấy nhầm phần tử bên phải khi hai giá bằng nhau.

Do đó lỗi chỉ xuất hiện khi có ít nhất hai chuyến cùng giá.

## 5. Lát cắt với k âm và cách sửa

Trong Python, lát cắt `a[:k]` với k âm sẽ lấy các phần tử từ đầu danh sách đến trước vị trí tính từ cuối.

Ví dụ:

```python
a = [1, 2, 3, 4, 5, 6]

print(a[:-1])
```

Kết quả:

```text
[1, 2, 3, 4, 5]
```

Vì vậy, với `k = -1`, mã cũ:

```python
ranked[:k]
```

sẽ lấy tất cả phần tử trừ phần tử cuối.

Với `k = 0`, `ranked[:0]` trả về list rỗng `[]`.

Cách sửa là kiểm tra k trước khi sắp xếp và cắt danh sách:

```python
if k <= 0:
    return []
```

Như vậy mọi trường hợp k bằng 0 hoặc số âm đều trả về list rỗng.

## 6. Dùng sorted thay thế

Có thể sử dụng:

```python
sorted(trips, key=lambda t: t[1])
```

Kết quả vẫn giữ đúng quy định cùng giá thì chuyến sớm hơn đứng trước.

Lý do: `sorted()` của Python là thuật toán sắp xếp ổn định. Khi hai chuyến có cùng giá, thứ tự tương đối ban đầu của chúng được giữ nguyên.

Do danh sách đầu vào đã được xếp theo giờ khởi hành nên các chuyến cùng giá vẫn giữ đúng thứ tự giờ.

Tuy nhiên, yêu cầu bài tập là tự viết `merge_sort_by`, vì vậy không thay thế bằng `sorted()` trong phần triển khai.

## 7. Độ phức tạp và ý tưởng khi k nhỏ

Với n chuyến:

- Merge sort có độ phức tạp thời gian O(n log n).
- Bộ nhớ phụ O(n) để lưu các danh sách trong quá trình trộn, cùng ngăn xếp đệ quy O(log n).
- Hàm cheapest cần lấy tối đa k mã chuyến sau khi sắp xếp.

Tổng độ phức tạp của cheapest:

- Thời gian: O(n log n).
- Bộ nhớ phụ: O(n).

Khi k rất nhỏ so với n, ví dụ k = 3 và có hàng nghìn chuyến, không nhất thiết phải sắp xếp toàn bộ danh sách.

Có thể sử dụng cấu trúc heap để tìm k phần tử nhỏ nhất, giảm thời gian xuống khoảng O(n log k). Cần bảo đảm cách xử lý phần tử bằng giá vẫn giữ thứ tự giờ ban đầu.

## 8. Bộ dữ liệu thử

### Bộ 1: k = 0

Dữ liệu: danh sách sáu chuyến mẫu, k = 0.

Kết quả mong đợi:

```text
[]
```

Kết quả thực tế:

```text
[]
```

### Bộ 2: k lớn hơn số chuyến

Dữ liệu: danh sách sáu chuyến mẫu, k = 10.

Kết quả mong đợi:

```text
['FT101', 'FT103', 'FT110', 'FT108', 'FT105', 'FT102']
```

Kết quả thực tế:

```text
['FT101', 'FT103', 'FT110', 'FT108', 'FT105', 'FT102']
```

### Bộ 3: Danh sách rỗng

Dữ liệu:

```python
trips = []
k = 3
```

Kết quả mong đợi:

```text
[]
```

Kết quả thực tế:

```text
[]
```

### Bộ 4: Ba chuyến cùng giá

Dữ liệu:

```python
trips = [
    ("05:30", 250, "FT001"),
    ("09:15", 250, "FT002"),
    ("13:00", 250, "FT003")
]
```

Kết quả mong đợi:

```text
['FT001', 'FT002', 'FT003']
```

Kết quả thực tế:

```text
['FT001', 'FT002', 'FT003']
```

### Kết luận

Lỗi của chương trình cũ nằm ở dấu `<` trong vòng trộn và việc chưa kiểm tra k âm trước khi cắt list.

Sau khi đổi thành `<=` và thêm điều kiện `k <= 0`, Merge sort giữ được tính ổn định, danh sách đầu vào không bị thay đổi và hàm cheapest đáp ứng đúng yêu cầu.
```

## 3. Kết quả chạy chương trình sau khi sửa

Với sáu chuyến mẫu, kết quả đúng là:

```text
Ba chuyến rẻ nhất: ['FT101', 'FT103', 'FT110']
Hai chuyến rẻ nhất: ['FT101', 'FT103']
Khách nhập -1: []
Khách nhập 10: 6 chuyến
```

Bốn bộ dữ liệu thử:

| Trường hợp | Kết quả |
|---|---|
| k = 0 | `[]` |
| k = 10 | Đủ 6 mã chuyến |
| List rỗng | `[]` |
| Ba chuyến cùng giá | Giữ đúng thứ tự giờ ban đầu |

## 4. Kiểm tra và nộp bài

Trong Terminal, chạy:

```bash
python chuyen_re_nhat.py
```

Sau đó chạy:

```bash
pytest -q
```

Bài có 5 test theo tệp bạn gửi. Kết quả cần đạt:

```text
.....                                                                    [100%]
5 passed
```

Cấu trúc thư mục:

```text
[Tên Lớp]_IT301_Session17_Ex07/
│
├── chuyen_re_nhat.py
├── test_chuyen_re_nhat.py
└── PHAN_TICH.md
```

