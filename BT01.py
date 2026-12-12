# n= int(input("Nhap vao bang cuu chuong muon tinh: "))
# print("bang cuu chuong", n,"la: ")
# for i in range(1,11):
#     print(f"{n}x{i}  = ",i*n)

def bang_cuu_chuong(n):
    print("bang cuu chuong", n,"la: ")
    for i in range(1,11):
        print(f"{n} x{i}  = ",i*n)
n= int(input("Nhap vao bang cuu chuong muon tinh: "))
bang_cuu_chuong(n)