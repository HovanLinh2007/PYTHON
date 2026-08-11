# Viết hàm is_even(n) trả về True nếu n là số chẵn, ngược lại trả về False. Gọi hàm để kiểm tra kết quả.
def is_even(n):
    if n % 2 == 0:
        return True
    else:
        return False
n = int(input("Nhap ma ban muon kiem tra: "))
ket_qua = is_even(n)
print(f"so {n} la chan?",ket_qua)