# Viết hàm find_max(lst) trả về giá trị lớn nhất trong danh sách.
def find_max(lst):
    so_lon_nhat = lst[0]
    for i in lst:
        if so_lon_nhat < i:
            so_lon_nhat = i
    return so_lon_nhat
lst = []
so_luong = int(input("Nhập số lượng danh sách: "))
for i in range(so_luong):
    nhap_so = int(input("Nhập số: "))
    lst.append(nhap_so)
ket_qua = find_max(lst)
print("Số lớn nhất là:", ket_qua)
