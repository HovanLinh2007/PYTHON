# Viết hàm sum_list(lst) trả về tổng các phần tử trong danh sách
def sum_list(lst):
    tong = 0
    for i in lst:
        tong += i
    return tong
lst = []
n = int(input("Nhập số lượng phần tử: "))
for i in range(n):
    x = int(input("Nhập số: "))
    lst.append(x)
ket_qua = sum_list(lst)
print("Tổng các phần tử trong danh sách là:", ket_qua)
