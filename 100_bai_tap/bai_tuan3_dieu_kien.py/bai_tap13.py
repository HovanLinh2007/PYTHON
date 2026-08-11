n = int(input("Nhập số nguyên dương n: "))
dem = 0
while n > 0:
    dem += 1
    n //= 10
print("Số chữ số là:", dem)