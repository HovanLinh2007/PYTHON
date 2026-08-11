# "Bài 4 – Đếm chữ số
# Viết chương trình nhập 1 chuỗi từ bàn phím, đếm xem trong chuỗi có bao nhiêu chữ số."
chuoi = input("Nhap chuoi bat ky: ")
dem = 0
for i in chuoi:
    if i.isdigit():
        dem += 1
print(f"Trong chuỗi có {dem} chữ số." if dem else "Trong chuỗi không có chữ số.")

    
