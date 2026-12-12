def print_multiplication_table(n):
    """In ra bảng cửu chương của số n (từ 1 đến 10)."""
    # Dùng vòng lặp for để duyệt các số từ 1 đến 10
    # range(1, 11) tạo ra dãy số: 1, 2, 3, ..., 10
    for i in range(1, 11):
        # Tính kết quả phép nhân
        ket_qua = n * i
        # In phép tính ra màn hình theo định dạng: n x i = kết quả
        print(f"{n} x {i} = {ket_qua}")


# Nhập số nguyên n từ bàn phím
# input() trả về chuỗi (str), nên dùng int() để chuyển sang số nguyên
n = int(input("Nhập số n: "))
# Gọi hàm để in bảng cửu chương của số n vừa nhập
print_multiplication_table(n)
