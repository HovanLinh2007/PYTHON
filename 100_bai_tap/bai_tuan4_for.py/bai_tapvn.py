# for i in range(1, 51):
#     if i % 2 == 0:
#         print(i, end=", ")

        # Khởi tạo số dư ban đầu
so_du = 1000  # Giả sử ban đầu có 1000 đơn vị tiền
while True:
    # Hiển thị menu
    print("\n----- MÁY ATM -----")
    print("1. Kiểm tra số dư")
    print("2. Nạp tiền")
    print("3. Rút tiền")
    print("4. Thoát")

    # Nhập lựa chọn từ người dùng
    lua_chon = input("Vui lòng chọn chức năng (1-4): ")

    if lua_chon == "1":
        print(f"Số dư hiện tại của bạn: {so_du} VNĐ")

    elif lua_chon == "2":
        nap_tien = int(input("Nhập số tiền cần nạp: "))
        if nap_tien > 0:
            so_du += nap_tien
            print(f"Nạp thành công! Số dư mới: {so_du} VNĐ")
        else:
            print("Số tiền nạp không hợp lệ!")

    elif lua_chon == "3":
        rut_tien = int(input("Nhập số tiền cần rút: "))
        if rut_tien > so_du:
            print("Số dư không đủ!")
        elif rut_tien <= 0:
            print("Số tiền rút không hợp lệ!")
        else:
            so_du -= rut_tien
            print(f"Rút tiền thành công! Số dư còn lại: {so_du} VNĐ")

    elif lua_chon == "4":
        print("Cảm ơn bạn đã sử dụng ATM. Tạm biệt!")
        break

    else:
        print("Lựa chọn không hợp lệ. Vui lòng chọn lại.")

