while True:
    print("*" * 45)
    print("CHƯƠNG TRÌNH HỌC THÔNG MINH".center(45))
    print("*" * 45)
    print("MENU".center(45, "="))
    print("1. Xem lịch")
    print("2. Tính lương")
    print("3. Xem lương")
    print("4. Xem thông tin nhân viên")
    print("5. Tính điểm học sinh")
    print("6. Thoát chương trình")
    while True:
        chon = input("Chọn (1-6): ")
        if chon.isdigit() and 1 <= int(chon) <= 6:
            chon = int(chon)
            break
        print("Phải nhập số từ 1 đến 6!")
    #  1. XEM LỊCH =
    if chon == 1:
        while True:
            while True:
                thang = input("Nhập tháng (1-12): ")
                if thang.isdigit() and 1 <= int(thang) <= 12:
                    thang = int(thang)
                    break
                print("Tháng phải từ 1 đến 12!")
            if thang in (1,3,5,7,8,10,12):
                print(f"Tháng {thang} có 31 ngày")
            elif thang in (4,6,9,11):
                print(f"Tháng {thang} có 30 ngày")
            else:
                while True:
                    nam = input("Nhập năm (>0): ")
                    if nam.isdigit():
                        nam = int(nam)
                        break
                    print("Năm phải là số dương!")
                if (nam % 400 == 0) or (nam % 4 == 0 and nam % 100 != 0):
                    print(f"Tháng 2 năm {nam} có 29 ngày")
                else:
                    print(f"Tháng 2 năm {nam} có 28 ngày")
            print("1. Quay lại menu chính")
            print("2. Tiếp tục xem lịch")
            chon = input("Chọn: ")
            if chon == "1":
                 break
    # 2. TÍNH LƯƠNG 
    elif chon == 2:
        while True:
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
            if gio <= 40:
                tong = gio * luong
            else:
                tong = 40 * luong + (gio - 40) * luong * 1.5
            print("Tổng tiền lương:", tong)
            print("1. Quay lại menu chính")
            print("2. Tiếp tục tính lương")
            chon = input("Chọn: ")
            if chon == "1":
                 break
    #  3. XEM LƯƠNG 
    elif chon == 3:
        while True:
            danh_sach = []
            while True:
                try:
                    tien = float(input("Nhập tiền lương (>0, nhập -1 để dừng): "))
                except:
                    print("Phải nhập số!")
                    continue
                if tien == -1:
                    break
                if tien <= 0:
                    print("Lương phải > 0!")
                    continue
                danh_sach.append(tien)
            if danh_sach:
                danh_sach.sort()
                print("Danh sách lương:", danh_sach)
            print("1. Quay lại menu chính")
            print("2. Nhập lại")
            chon = input("Chọn: ")
            if chon == "1":
                 break
    #  4. THÔNG TIN NHÂN VIÊN 
    elif chon == 4:
        while True:
            ten = input("Nhập tên nhân viên: ").strip()
            if ten == "":
                print("Tên không được rỗng!")
                continue
            ten = ten.title()
            tach = ten.split()
            print("Họ và tên lót:", " ".join(tach[:-1]))
            print("Tên:", tach[-1])
            print("Họ tên đầy đủ:", ten)
            print("1. Quay lại menu chính")
            print("2. Nhập tiếp")
            chon = input("Chọn: ")
            if chon == "1":
                 break
    # 5. TÍNH ĐIỂM 
    elif chon == 5:
        while True:
            while True:
                so_mon = input("Số môn học (>0): ")
                if so_mon.isdigit() and int(so_mon) > 0:
                    so_mon = int(so_mon)
                    break
                print("Số môn phải là số dương!")
            tong_he_so = 0
            tong_diem = 0
            for i in range(1, so_mon + 1):
                while True:
                    try:
                        diem = float(input(f"Điểm môn {i} (0-10): "))
                        if 0 <= diem <= 10:
                            break
                    except:
                        print("Điểm không hợp lệ!")
                while True:
                    try:
                        he_so = float(input(f"Hệ số môn {i} (1,1.5,2,2.5,3): "))
                        if he_so in (1,1.5,2,2.5,3):
                            break
                    except:
                        print("Hệ số không hợp lệ!")
                tong_he_so += he_so
                tong_diem += diem * he_so
            dtb = tong_diem / tong_he_so
            print("Số môn:", so_mon)
            print("Tổng hệ số:", tong_he_so)
            print(f"Điểm trung bình: {dtb:.2f}")
            print("1. Quay lại menu chính")
            print("2. Tính lại")
            chon = input("Chọn: ")
            if chon == "1":
                 break
    #  6. THOÁT =====
    else:
        print("Cảm ơn bạn đã tin tưởng và sử dụng chường trình của chung tôi")
    while True:
        print("1. Quay lại menu chính")
        chon = input("Chọn: ")
        if chon == "1":
                 break