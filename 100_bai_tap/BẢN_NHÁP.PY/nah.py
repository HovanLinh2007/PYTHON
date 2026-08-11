# Nhập n
n = -1
while n < 1:
    n = int(input("Nhập số lượng (n >= 1): "))

# Nhập danh sách
ds_so = []
for index in range(n):
    gia_tri = int(input(f"Nhập số thứ {index + 1}: "))
    ds_so.append(gia_tri)

print("Danh sách đã nhập:", ds_so)

# Câu 1: Các số > 10
ds_lon_hon_10 = []
for so in ds_so:
    if so > 10:
        ds_lon_hon_10.append(so)

if not ds_lon_hon_10:
    print("Danh sách không có số lớn hơn 10")
else:
    print("Danh sách các số lớn hơn 10:", ds_lon_hon_10)

# Câu 2: Số chẵn / số lẻ
ds_so_chan = []
ds_so_le = []

for so in ds_so:
    if so >= 0:
        if so % 2 == 0:
            ds_so_chan.append(so)
        else:
            ds_so_le.append(so)

print("Danh sách số chẵn:", ds_so_chan if ds_so_chan else "Không có")
print("Danh sách số lẻ:", ds_so_le if ds_so_le else "Không có")

# Câu 3: Small - Medium - Large
for so in ds_so:
    if so < 5:
        print(f"Số {so} là Small")
    elif 5 <= so <= 10:
        print(f"Số {so} là Medium")
    else:
        print(f"Số {so} là Large")

# Câu 4: Số âm → 0
for index in range(len(ds_so)):
    if ds_so[index] < 0:
        ds_so[index] = 0

print("Sau khi đổi số âm thành 0:", ds_so)

# Câu 5: Nhân đôi số chẵn
for index in range(len(ds_so)):
    if ds_so[index] % 2 == 0:
        ds_so[index] *= 2

print("Sau khi nhân đôi số chẵn:", ds_so)
