so_chia = float(input("Nhập số chia: "))
so_bi_chia = float(input("Nhập số bị chia: "))
thuong = so_bi_chia / so_chia
if so_bi_chia == 0:
    print("Xin vui lòng nhập lại số bị chia")
elif so_chia == 0:
    print("Xin vui lòng nhập lại số chia")
else:
    print(f"Kết quả: {thuong}")



