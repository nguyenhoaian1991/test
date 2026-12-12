# Định nghĩa hàm cộng hai số a và b
def sum(a, b):
    return a + b  # Trả về tổng của a và b


# Định nghĩa hàm trừ hai số a và b
def subtract(a, b):
    return a - b  # Trả về hiệu của a và b


# Định nghĩa hàm nhân hai số a và b
def multiply(a, b):
    return a * b  # Trả về tích của a và b


# Định nghĩa hàm chia hai số a và b
def divide(a, b):
    if b == 0:  # Kiểm tra nếu số chia b bằng 0
        return "Không thể chia cho 0"  # Trả về thông báo lỗi
    return a / b  # Trả về thương của a và b


# Nhập hai số a và b từ bàn phím (dùng float để nhập được cả số thập phân)
a = float(input("Nhập số a: "))
b = float(input("Nhập số b: "))

# Dùng vòng lặp while True để lặp lại việc nhập n cho đến khi hợp lệ
while True:
    # In menu lựa chọn phép tính
    print("Chọn phép tính: 1. Cộng | 2. Trừ | 3. Nhân | 4. Chia")
    # Nhập lựa chọn n và chuyển sang số nguyên (int)
    n = int(input("Nhập n (1 - 4): "))

    # Kiểm tra nếu n nằm ngoài khoảng từ 1 đến 4
    if n < 1 or n > 4:
        print("không tồn tại phép tính")  # In thông báo lỗi và vòng lặp tiếp tục yêu cầu nhập lại
    else:
        # Nếu n hợp lệ (1 đến 4), kiểm tra từng trường hợp để gọi hàm tương ứng
        if n == 1:
            print("Kết quả:", sum(a, b))
        elif n == 2:
            print("Kết quả:", subtract(a, b))
        elif n == 3:
            print("Kết quả:", multiply(a, b))
        elif n == 4:
            print("Kết quả:", divide(a, b))
        break  # Thoát khỏi vòng lặp sau khi đã tính xong
