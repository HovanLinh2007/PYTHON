# Bài 1 . Nhập n số tự nhiên từ bàn phím, n được nhập từ bàn phím
n =-1
while n<0:
    n = int(input("Nhập số lượng (n>=1): "))
danh_sach =[]
for i in range(n):
    gia_tri = int(input(f"Nhập số thứ tự {i+1}: "))
    danh_sach.append(gia_tri)
print("Danh sách đã nhập:",danh_sach)
#Câu 1. Duyệt qua từng số trong danh sách, hiển thị tất cả các số lớn hơn 10
ds_lon_hon_10 =[]
for so in danh_sach:
    if so > 10:
        ds_lon_hon_10.append(so)
if ds_lon_hon_10 == []:
    print("Danh sách không có số lơn hơn 10")
else: 
    print("Danh sách các số lơn hơn 10:",ds_lon_hon_10)
# Câu 2. Duyệt qua từng số trong danh sách, nếu số đó là số lẻ hiển thị "Số ... là số lẻ" ; Nếu đó là số chẵn, hiển thị "Số ... là số chẵn"
ds_so_le = []
ds_so_chan = []
for so in danh_sach:
    if so % 2 ==0:
        ds_so_chan.append(so)
    else:
        ds_so_le.append(so)
if ds_so_chan == []:
   print(f"Danh sách số chẵn: không có")
else:
    print("Danh sách số Chẵn:",ds_so_chan)
if ds_so_le ==[]:
    print(f"Danh sách số lẻ: không có") 
else:
    print("Danh sách số lẻ:",ds_so_le)
# Câu 3. Duyệt qua từng số trong danh sách, nếu số <5 hiển thị "Small", nếu >=5 và <=10 thì hiển thị "Medium", ngược lại hiển thị "Large"
for so in danh_sach:
    if so<5:
        print(f"Số {so} là Small")
    elif 5<=so<=10:
        print(f"Số {so} là Medium")
    else:
        print(f"Số {so} là Large")
# Câu 4. Duyệt qua từng số trong danh sách, nếu số đó là số âm, thì thay đổi giá trị của nó thành 0
for index in range(len(danh_sach)):
    if danh_sach[index] < 0:
        danh_sach[index]=0
print("Danh sách sau khi đổi số âm thành số 0 :",danh_sach)
# Câu 5. Duyệt qua từng số trong danh sách, nếu số đó là số chẵn, thì hãy đổi giá trị của nó bằng cách nhân đôi lên
for w in range(len(danh_sach)):
    if danh_sach[w]%2==0:
        danh_sach[w]*=2
print("Danh sach sau Khi nhân đôi số chẵn:",danh_sach)

        