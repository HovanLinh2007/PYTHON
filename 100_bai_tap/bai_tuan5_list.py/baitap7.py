#  Câu 2. Tỉnh tổng các số trong danh sách.
# Bài 2. Cho người dùng nhập, n số tự nhiên từ bàn phím và lưu vào danh sách, nhập đến khi nhập số âm thì dừng lại.
danh_sach = []
while True:
    x = int(input("Nhập số n: "))
    if x < 0:
        break
    danh_sach.append(x)
print("danh sách của các số: ",danh_sach)
tong = 0
for i in danh_sach:
    tong+=i
print("Tổng của các danh sách: ",tong)