# Viết hàm sum_to_n(n) trả về tổng các số từ 1 đến n. Gọi hàm để kiểm tra kết quả.
def sum_to_n(n):
    tong = 0
    for i in range(1, n + 1):
        tong = tong + i
    return tong
n = int(input("Nhập số n: "))
ket_qua = sum_to_n(n)
print("Tổng từ 1 đến n là:", ket_qua)

