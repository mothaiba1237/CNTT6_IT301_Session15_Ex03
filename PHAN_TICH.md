# PHÂN TÍCH LỖI INSERTION SORT – LAZADA

## 1. Chạy tay mã nguồn hiện tại

Dữ liệu ban đầu:

```python
scores = [78, 92, 85, 64, 97]
```

### Lượt i = 1

- Giá trị cần chèn: 92.
- j = 0.
- Điều kiện `j > 0` sai nên không thực hiện dịch.
- List sau lượt:

```python
[78, 92, 85, 64, 97]
```

### Lượt i = 2

- Giá trị cần chèn ban đầu: 85.
- j = 1.
- So sánh 92 > 85: đúng.
- Dịch scores[1] sang scores[2].
- Giá trị 85 bị ghi đè bởi 92.
- Sau lần dịch đầu tiên:

```python
[78, 92, 92, 64, 97]
```

- j = 0, điều kiện `j > 0` sai.
- Gán scores[1] = scores[2] = 92.
- List sau lượt:

```python
[78, 92, 92, 64, 97]
```

### Lượt i = 3

- Giá trị cần chèn ban đầu: 64.
- j = 2.
- So sánh 92 > 64: đúng.
- Dịch scores[2] sang scores[3].
- Giá trị 64 bị ghi đè.
- Sau lần dịch đầu tiên:

```python
[78, 92, 92, 92, 97]
```

- j = 1.
- So sánh 92 > 92: sai.
- Gán scores[2] = scores[3] = 92.
- List sau lượt:

```python
[78, 92, 92, 92, 97]
```

### Lượt i = 4

- Giá trị cần chèn: 97.
- j = 3.
- So sánh 92 > 97: sai.
- Không có phần tử nào được dịch.
- List sau lượt:

```python
[78, 92, 92, 92, 97]
```

### Kết luận lỗi thứ nhất

Dòng gây mất giá trị cần chèn là:

```python
scores[j + 1] = scores[j]
```

Nguyên nhân: chương trình không lưu giá trị cần chèn vào biến `key` trước khi dịch. Khi dịch phần tử, giá trị ban đầu tại `scores[i]` bị ghi đè.

Lỗi chỉ xảy ra khi có ít nhất một lần dịch vì khi không dịch, giá trị ban đầu chưa bị ghi đè.

Lỗi liên quan đến bước B3 và B5:
- B3: Không giữ lại giá trị cần chèn.
- B5: Không thể chèn lại giá trị ban đầu vì đã bị mất.

## 2. Phân tích lỗi không chèn được vào ô 0

Dữ liệu:

```python
board = [61, 70, 84, 90, 55]
```

Xét lượt chèn 55:

- i = 4, j = 3.
- So sánh 90 > 55: đúng.
- Dịch 90 sang phải.

```python
[61, 70, 84, 90, 90]
```

- j = 2.
- So sánh 84 > 55: đúng nhưng chương trình đang đọc giá trị đã bị ghi đè tại scores[i].
- Do đó, chương trình không còn giữ được giá trị 55.

Kết quả cuối cùng của mã lỗi:

```python
[61, 70, 84, 90, 90]
```

Dòng gây lỗi thứ hai:

```python
while j > 0 and scores[j] > scores[i]:
```

Nguyên nhân: điều kiện `j > 0` khiến vòng lặp dừng khi j = 0, không cho phép dịch phần tử ở ô 0.

Lỗi liên quan đến:
- B4: Điều kiện vòng dịch sai, phải sử dụng `j >= 0`.
- B5: Giá trị cần chèn không được đặt đúng vào đầu bảng.

## 3. Hai lỗi cần sửa

Lỗi 1: Không lưu giá trị cần chèn.

Sửa bằng:

```python
key = scores[i]
```

Sau đó sử dụng `key` để so sánh và chèn.

Lỗi 2: Điều kiện vòng lặp không cho phép xét ô 0.

Sửa:

```python
while j >= 0 and scores[j] > key:
```

Điều kiện `j >= 0` phải đứng trước để tránh truy cập sai chỉ số.

## 4. Sau khi sửa, chèn shop 55

Dữ liệu:

```python
[61, 70, 84, 90, 55]
```

Giá trị cần chèn:

```python
key = 55
```

Quá trình dịch:

| Lần | So sánh | Kết quả |
|---|---|---|
| 1 | 90 > 55 | Dịch 90 |
| 2 | 84 > 55 | Dịch 84 |
| 3 | 70 > 55 | Dịch 70 |
| 4 | 61 > 55 | Dịch 61 |

Sau khi dịch:

```python
[61, 61, 70, 84, 90]
```

Lúc này j = -1, vòng lặp dừng vì điều kiện `j >= 0` sai.

Chèn key = 55 vào vị trí j + 1 = 0.

Kết quả:

```python
[55, 61, 70, 84, 90]
```

Số phần tử được dịch: 4.

Vòng dịch dừng vì đã đi hết phần tử bên trái.

## 5. Nếu đảo thứ tự hai điều kiện

Nếu viết:

```python
while scores[j] > key and j >= 0:
```

Khi chèn 55, sau khi dịch hết các phần tử, j sẽ bằng -1.

Python sẽ kiểm tra `scores[-1]` trước vì điều kiện bên trái được thực hiện trước.

Python cho phép chỉ số âm nên `scores[-1]` truy cập phần tử cuối cùng thay vì báo lỗi ngay.

Chương trình có thể tiếp tục dịch sai, làm hỏng dữ liệu và cuối cùng gây lỗi `IndexError` khi chỉ số âm vượt giới hạn list.

Vì vậy, phải viết:

```python
while j >= 0 and scores[j] > key:
```

## 6. Độ phức tạp phép so sánh

Giả sử bảng đã có n shop và thêm một shop mới vào cuối.

- Ít nhất: 1 phép so sánh, khi điểm shop mới lớn hơn hoặc bằng điểm cuối cùng của bảng.
- Nhiều nhất: n phép so sánh, khi điểm shop mới nhỏ hơn tất cả các shop hiện có.

Trường hợp đặc biệt n = 0 thì không cần phép so sánh nào.

## 7. Bốn bộ dữ liệu kiểm thử

### Test 1: List rỗng

Đầu vào:

```python
[]
```

Kết quả mong đợi:

```python
[]
```

### Test 2: List một phần tử

Đầu vào:

```python
[85]
```

Kết quả mong đợi:

```python
[85]
```

### Test 3: Có điểm trùng nhau

Đầu vào:

```python
[80, 60, 80, 60]
```

Kết quả mong đợi:

```python
[60, 60, 80, 80]
```

### Test 4: Phần tử nhỏ nhất nằm cuối

Đầu vào:

```python
[61, 70, 84, 90, 55]
```

Kết quả mong đợi:

```python
[55, 61, 70, 84, 90]
```

## 8. Kết quả chương trình sau khi sửa

Chạy:

```bash
python diem_uy_tin.py
```

Kết quả mong đợi:

```text
Điểm uy tín tăng dần: [64, 78, 85, 92, 97]
Bảng sau khi thêm shop mới 55 điểm: [55, 61, 70, 84, 90]
```

Chạy kiểm thử:

```bash
pytest -q
```

Yêu cầu: cả 5 test đều PASS.

## 9. Kết luận

Chương trình cũ có hai lỗi:

1. Không lưu giá trị cần chèn trước khi dịch phần tử, làm mất dữ liệu.
2. Sử dụng `j > 0` thay vì `j >= 0`, khiến phần tử nhỏ nhất không thể được chèn vào đầu list.

Sau khi sửa bằng biến `key` và điều kiện `j >= 0`, thuật toán Insertion Sort hoạt động đúng theo đặc tả, sắp xếp tăng dần tại chỗ và giữ nguyên các phần tử trùng nhau.