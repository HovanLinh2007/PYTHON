# Viết hàm count_digits(s) trả về số lượng ký tự là chữ số trong chuỗi.
def count_digits(s):
    so_luong = 0
    for i in s:
        if i.isdigit():
            so_luong +=1
    return so_luong
s = input("Nhap chuoi: ")
ket_qua = count_digits(s)
print("so luong ky tu so la:",ket_qua)