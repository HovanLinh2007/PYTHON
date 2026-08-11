# Viết hàm c_to_f(c) trả về nhiệt độ Fahrenheit từ Celsius
def c_to_f(c):
    return c * 9 / 5 + 32
c = float(input("Nhập nhiệt độ Celsius: "))
ket_qua = c_to_f(c)
print("Nhiệt độ Fahrenheit là:", ket_qua)
