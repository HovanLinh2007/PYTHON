def tinh_luong(gio,luong):
    if gio <= 40:
        return gio * luong
    else:
       return 40 * luong + (gio - 40) * luong * 1.5
while True:
    gio = input("Nhập số giờ (>=0): ")
    if gio.isdigit():
        gio = int(gio)
        break
    print("Số giờ không hợp lệ!")
while True:
    luong = input("Nhập tiền lương (>0): ")
    try:
        luong = float(luong)
        if luong > 0:
                break
    except:
        print("Lương phải số dương!")
print("Tổng tiền lương:", tinh_luong(gio,luong))

