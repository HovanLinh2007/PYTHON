a = int(input("Nhap so a: "))
b = int(input("Nhap so b: "))
c = int(input("Nhap so c: "))
if a >= b and a >= c:
    print(f"{a} la so lon nhat")
elif b >= a and b >= c:
    print(f"{b} la so lon nhat")
else:
    print(f"{c} la so lon nhat")
