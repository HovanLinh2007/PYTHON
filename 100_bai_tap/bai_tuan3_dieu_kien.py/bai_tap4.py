h = int(input("Nhập giờ (0-23): "))
if h < 0 or h > 23:
    print("Giờ không hợp lệ")
elif 5 <= h <= 11:
    print("Buổi sáng")
elif 12 <= h <= 17:
    print("Buổi chiều")
else:
    print("Buổi tối")
