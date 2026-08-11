# Bài 2. Cho người dùng nhập, n số tự nhiên từ bàn phím và lưu vào danh sách, nhập đến khi nhập số âm thì dừng lại.
#  Câu 1. Hiển thị danh sách các số đã nhập.
danh_sach = []
while True:
    x = int(input("Nhập số n: "))
    if x < 0:
        break
    danh_sach.append(x)
print("danh sách của các số: ",danh_sach)
