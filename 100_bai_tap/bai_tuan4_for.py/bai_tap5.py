n = int(input("Nhập bảng cửu chương bạn thích: "))
if n > 9:
    print("Xin vui lòng nhập bảng cửu chương từ bảng cửu 2 đến 9")
else:
    print(f"Bảng cửu chương {n}")
    for i in range(1,11):
        print(f"{n} * {i} = {n*i}")

