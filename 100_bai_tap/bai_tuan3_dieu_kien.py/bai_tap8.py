diem = float(input("Nhập điểm của bạn: "))
if diem >10:
    print("Điểm không hợp lệ xin vui lòng nhập lại")
elif 8 <= diem <=10:
    print("Điểm A")
elif 6 <= diem <=7:
    print("Điểm B")
elif 4 <= diem <= 5:
    print("Điểm C")
else:
    print("Điểm F")
