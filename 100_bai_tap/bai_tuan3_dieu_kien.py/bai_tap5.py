nam_sinh = int(input("Nhap nam sinh: "))
if nam_sinh >= 2025 or nam_sinh < 1900:
    print("Nam sinh khong le")
elif 1965 <= nam_sinh <= 1980:
    print("Gen x")
elif 1981 <= nam_sinh <= 1986:
    print("Gen y")
elif 1997 <= nam_sinh <= 2012:
    print("Gen z")
else:
    print("Baby Boomer")
