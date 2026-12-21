
def insertion_sort(scores):
    # Xếp tại chỗ list điểm uy tín tăng dần bằng Insertion Sort.
    for i in range(1, len(scores)):
        # B3: Lưu giá trị cần chèn
        key = scores[i]

        j = i - 1

        # B4: Dịch các phần tử lớn hơn key sang phải
        while j >= 0 and scores[j] > key:
            scores[j + 1] = scores[j]
            j -= 1

        # B5: Chèn key vào vị trí thích hợp
        scores[j + 1] = key


if __name__ == "__main__":
    scores = [78, 92, 85, 64, 97]
    insertion_sort(scores)
    print("Điểm uy tín tăng dần:", scores)

    board = [61, 70, 84, 90]
    board.append(55)
    insertion_sort(board)
    print("Bảng sau khi thêm shop mới 55 điểm:", board)
