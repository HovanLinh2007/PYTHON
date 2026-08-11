# def count_chars(s):
#     return len(s)
# s = input("Nhập chuỗi: ")
# ket_qua = count_chars(s)
# print("Số ký tự trong chuỗi là:", ket_qua)

def count_chars(s):
    dem = 0
    for _ in s:
        dem += 1
    return dem

s = input("Nhập chuỗi: ")
ket_qua = count_chars(s)
print("Số ký tự trong chuỗi là:", ket_qua)
