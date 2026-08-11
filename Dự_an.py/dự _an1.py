while True:
    print("*" * 45)
    print(" CHƯƠNG TRÌNH HỌC THÔNG MINH ".center(45, "*"))
    print("*" * 45)

    print(" MENU ".center(45, "="))
    print("Xin vui lòng chọn: ")
    print("1. xem lịch ")
    print("2. Tính lương ")
    print("3. Xem lương ")
    print("4. Xem thông tin nhân viên ")
    print("5. Tính điểm học sinh ")
    print("6. Thoát chương trình ")

    while True:
        chon_mune = input("Xin vui long chon (1-6): ")
        if chon_mune.isdigit():
            chon_mune = int(chon_mune)
            break
        else:
            print("Vui lòng nhập số!")

    # xem lịch
    if chon_mune == 1:
        while True:
            thang = int(input("Xin vui long nhập tháng: "))

            if thang in [1, 3, 5, 7,8, 10, 12]:
                print(f"Tháng {thang} có 31 ngày")
            elif thang in [4, 6, 9,11]:
                print(f"Tháng {thang} có 30 ngày ")
            elif thang == 2:
                nam = int(input("Xin vui long nhập năm "))
                if (nam % 400 == 0) or (nam % 4 == 0 and nam % 100 != 0):
                    print(f"Tháng 2 năm {nam} có 29 ngày (năm nhuận)")
                else:
                    print(f"Tháng 2 năm {nam} có 28 ngày ")
            else:
                print(f"Số chọn {thang} không hợp lệ")

            print("1. Quy lại menu chính ")
            print("2. Tiếp tục xem lịch")
            luu_chon = int(input("Mời bạn chọn: "))
            if luu_chon == 1:
                break

    # tính lương
    elif chon_mune == 2:
        while True:
            nhap_so_gio = int(input("Nhập số giờ: "))
            nhap_luong = float(input("Nhập tiền lương: "))

            if nhap_so_gio < 40:
                tong_tien_luong = nhap_so_gio * nhap_luong
            else:
                tong_tien_luong = nhap_luong * (40 + (nhap_so_gio - 40) * 1.5)

            print("Tổng tiền lương", tong_tien_luong)

            print("1. Quy lại menu chính ")
            print("2. Tiếp tục tính lương ")
            luu_chon = int(input("Mời bạn chọn: "))
            if luu_chon == 1:
                break

    # xem lương
    elif chon_mune == 3:
        while True:
            danh_sach_luong = []

            while True:
                tien_luong = float(input("Nhập tiền lương (Nhập số âm để dừng): "))
                if tien_luong < 0:
                    break
                danh_sach_luong.append(tien_luong)

            danh_sach_luong.sort()
            print("Danh sách lương:", danh_sach_luong)

            print("1. Quay lại menu chính")
            print("2. Tiếp tục nhập lương")
            chon = int(input("Mời bạn chọn: "))
            if chon == 1:
                break

    # thông tin nhân viên
    elif chon_mune == 4:
        while True:
            ten = input("Nhập tên nhân viên: ")
            ten = ten.title()

            danh_ten_tu = ten.split()
            ten_rieng = danh_ten_tu[-1]
            ho_ten_lot = danh_ten_tu[:-1]

            print("Họ và tên lot của nhân viên là:", ho_ten_lot)
            print("Tên nhân viên:", ten_rieng)
            print("Họ và tên đầy đủ của nhân viên:", ten)

            print("1. Quay lại menu chính")
            print("2. Tiếp tục nhập tên")
            chon = int(input("Mời bạn chọn: "))
            if chon == 1:
                break

    # tính điểm học sinh
    elif chon_mune == 5:
        while True:
            while True:
                so_mon = int(input("Tổng số môn học cần tính ĐTB: "))
                if so_mon > 0:
                    break
                else:
                    print("Số môn phải lớn hơn 0, nhập lại!")

            tong_he_so = 0
            tong_diem = 0

            for i in range(1, so_mon + 1):
                while True:
                    diem = float(input(f"Điểm môn học {i}: "))
                    if 0 <= diem <= 10:
                        break
                    else:
                        print("Điểm phải từ 0 đến 10!")

                while True:
                    he_so = float(input(f"Hệ số môn học {i} (1, 1.5, 2, 2.5, 3): "))
                    if he_so in (1, 1.5, 2, 2.5, 3):
                        break
                    else:
                        print("Hệ số không hợp lệ!")

                tong_he_so += he_so
                tong_diem += diem * he_so

            diem_tb = tong_diem / tong_he_so

            print("Số môn học:", so_mon)
            print("Tổng số hệ số:", tong_he_so)
            print(f"Điểm trung bình của {so_mon} môn học: {diem_tb}")

            print("1. Quay lại menu chính")
            print("2. Tiếp tục tính điểm")
            chon = int(input("Mời bạn chọn: "))
            if chon == 1:
                break

    elif chon_mune == 6:
        print("Cảm ơn bạn đã sử dụng chương trình!")
        break

                
                    



        


       




                


            
            
            
                    
    

        
   

    
