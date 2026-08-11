def xem_lich (thang):
    if thang in (1,3,5,7,8,10,12):
        return 31
    elif thang in (4,6,9,11):
        return 30
    else:
        if (nam % 400 == 0) or (nam % 4 == 0 and nam % 100 != 0):
            return 29
        else:
            return 28 
while True:
    thang = input("Nhập tháng (1-12): ")
    if thang.isdigit() and 1 <= int(thang) <= 12:
        thang = int(thang)
        break
    print("Tháng phải từ 1 đến 12!")
if thang ==2:
    while True:
        nam = input("Nhập năm (>0): ")
        if nam.isdigit() and int(nam) > 0:
            nam = int(nam)
            break
        print("Năm phải là số dương!")
ket_qua =xem_lich (thang)
print(f"Tháng {thang} có {ket_qua} ngày")
