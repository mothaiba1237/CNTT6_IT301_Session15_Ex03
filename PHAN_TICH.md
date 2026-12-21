# PHÂN TÍCH LỖI INSERTION SORT – LAZADA

## 1. Chạy tay mã nguồn hiện tại

Dữ liệu ban đầu: `[78, 92, 85, 64, 97]`

| Lượt i | Giá trị cần chèn | Lần dịch đầu tiên | List sau lượt |
|---|---:|---|---|
| 1 | 92 | Không dịch | [78, 92, 85, 64, 97] |
| 2 | 85 | 92 dịch từ ô 1 sang ô 2 | [78, 92, 92, 64, 97] |
| 3 | 64 | 92 dịch từ ô 2 sang ô 3 | [78, 92, 92, 92, 97] |
| 4 | 97 | Không dịch | [78, 92, 92, 92, 97] |

**Lỗi 1: Mất giá trị cần chèn**

Dòng gây lỗi:

```python
scores[j + 1] = scores[j]
```

Do không lưu giá trị cần chèn vào biến `key`, phần tử ban đầu bị ghi đè khi dịch. Lỗi chỉ xảy ra khi có ít nhất một lần dịch.

Liên quan B3 và B5: không giữ giá trị ở B3 nên không thể chèn lại giá trị ban đầu ở B5.

## 2. Lỗi không chèn được vào ô 0

Dữ liệu: `[61, 70, 84, 90, 55]`

Chạy với điều kiện hiện tại `j > 0`:

- 90 > 55: dịch 90 sang phải.
- j = 2, lúc này scores[2] = 84 và scores[4] = 90.
- 84 > 90: sai, vòng lặp dừng.
- Gán scores[3] = scores[4] = 90.

Kết quả:

```python
[61, 70, 84, 90, 90]
```

Dòng gây lỗi:

```python
while j > 0 and scores[j] > scores[i]:
```

Điều kiện `j > 0` không cho phép xét ô 0.

Lỗi thuộc B4 vì điều kiện vòng lặp sai, dẫn đến B5 không thể chèn phần tử vào đầu bảng.

## 3. Sau khi sửa

Sử dụng biến `key` để giữ giá trị cần chèn và điều kiện `j >= 0`.

Khi chèn 55 vào `[61, 70, 84, 90]`:

- 90 > 55: dịch 90.
- 84 > 55: dịch 84.
- 70 > 55: dịch 70.
- 61 > 55: dịch 61.

Có 4 phần tử được dịch.

Sau đó j = -1, vòng lặp dừng vì điều kiện `j >= 0` sai. Chèn 55 vào ô 0.

Kết quả:

```python
[55, 61, 70, 84, 90]
```

## 4. Nếu đảo thứ tự điều kiện

Nếu viết:

```python
while scores[j] > key and j >= 0:
```

Khi j = -1, Python vẫn truy cập `scores[-1]` vì chỉ số âm hợp lệ. Điều này có thể làm dịch sai dữ liệu và cuối cùng gây `IndexError` khi chỉ số vượt giới hạn list.

Vì vậy phải đặt `j >= 0` trước.

## 5. Số phép so sánh

Với bảng đã có n shop và thêm một shop mới:

- Ít nhất: 1 phép so sánh, khi điểm mới lớn hơn hoặc bằng điểm cuối.
- Nhiều nhất: n phép so sánh, khi điểm mới nhỏ hơn tất cả shop hiện có.
- Nếu n = 0: 0 phép so sánh.

## 6. Kiểm thử bốn trường hợp

| Trường hợp | Dữ liệu đầu vào | Kết quả mong đợi |
|---|---|---|
| List rỗng | [] | [] |
| Một phần tử | [85] | [85] |
| Điểm trùng | [80, 60, 80, 60] | [60, 60, 80, 80] |
| Nhỏ nhất ở cuối | [61, 70, 84, 90, 55] | [55, 61, 70, 84, 90] |

Kết quả chạy thực tế sau khi sửa: trùng với các kết quả mong đợi trên.

## 7. Kết quả chương trình

Chạy lệnh:

```bash
python diem_uy_tin.py
```

Kết quả:

```text
Điểm uy tín tăng dần: [64, 78, 85, 92, 97]
Bảng sau khi thêm shop mới 55 điểm: [55, 61, 70, 84, 90]
```

Chạy kiểm thử:

```bash
pytest -q
```

Yêu cầu: 5 test PASS.

## 8. Kết luận

Chương trình có hai lỗi: không lưu giá trị cần chèn và điều kiện `j > 0` không cho phép dịch phần tử ở ô 0.

Sau khi sửa bằng biến `key` và điều kiện `j >= 0`, thuật toán Insertion Sort sắp xếp tăng dần đúng yêu cầu, không làm mất dữ liệu.