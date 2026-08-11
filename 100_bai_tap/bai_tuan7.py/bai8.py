# Viết hàm average(a, b, c) trả về giá trị trung bình của 3 số
def average(a, b, c):
    return (a + b + c) / 3
a = float(input("Nhập số a: "))
b = float(input("Nhập số b: "))
c = float(input("Nhập số c: "))
ket_qua = average(a, b, c)
print(f"Trung bình của ba số {a}, {b}, {c} là {ket_qua:.2f}")
