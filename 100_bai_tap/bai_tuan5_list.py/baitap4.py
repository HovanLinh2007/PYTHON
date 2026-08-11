#  Câu 4. Duyệt qua từng số trong danh sách, nếu số đó là số âm, thì thay đổi giá trị của nó thành 0
a = [5, 12, -2, -50, 7, 20, 3, -1]
for i in range(len(a)):
    if a[i] < 0:
        a[i] = 0
print(a)