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

    chon = int(input("Xin vui lòng chọn (1-6): "))

    # ===== 1. XEM LỊCH =====
    if chon == 1:
        thoat_xem_lich = False   # biến cờ
        while True:
            thang = int(input("Nhập tháng: "))

            if thang in [1, 3, 5, 7, 8, 10, 12]:
                print(f"Tháng {thang} có 31 ngày")

            elif thang in [4, 6, 9, 11]:
                print(f"Tháng {thang} có 30 ngày")

            elif thang == 2:
                nam = int(input("Nhập năm: "))
                if (nam % 400 == 0) or (nam % 4 == 0 and nam % 100 != 0):
                    print(f"Tháng 2 năm {nam} có 29 ngày (năm nhuận)")
                else:
                    print(f"Tháng 2 năm {nam} có 28 ngày")
            else:
                print("❌ Tháng không hợp lệ")

            print("\n1. Quay lại menu chính")
            print("2. Tiếp tục xem lịch")

            while True:
                lua_chon = int(input("Mời bạn chọn: "))
                if lua_chon == 1:
                    thoat_xem_lich = True
                    break
                elif lua_chon == 2:
                    break
                else:
                    print("❌ Chỉ được nhập 1 hoặc 2")

            if thoat_xem_lich:
                break

    # ===== 2. TÍNH LƯƠNG =====


