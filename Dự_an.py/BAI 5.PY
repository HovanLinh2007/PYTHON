# Nhập số môn học
while True:
    so_mon = int(input("Tổng số môn học cần tính ĐTB: "))
    if so_mon > 0:
        break
    else:
        print("Số môn phải lớn hơn 0, nhập lại!")

tong_he_so = 0
tong_diem = 0
for i in range(1, so_mon + 1):
    while True:
        diem = float(input(f"Điểm môn học {i}: "))
        if 0 <= diem <= 10:
            break
        else:
            print("Điểm phải từ 0 đến 10!")
    while True:
        he_so = float(input(f"Hệ số môn học {i} hệ số là (1, 1.5, 2, 2.5): "))
        if he_so == 1 or he_so == 1.5 or he_so == 2 or he_so == 2.5 or he_so == 3:
            break
        else:
            print("Hệ số chỉ được là 1, 1.5, 2, 2.5 hoặc 3!")
    tong_he_so = tong_he_so + he_so
    tong_diem = tong_diem + diem * he_so
diem_tb = tong_diem / tong_he_so

print("Số môn học:", so_mon)
print("Tổng số hệ số:", tong_he_so)
print(f"Điểm trung bình của {so_mon} môn học:{diem_tb:.2f}")



