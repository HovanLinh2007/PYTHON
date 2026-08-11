	
# Bài 3 – Đếm chữ cái
# Viết chương trình nhập 1 chuỗi từ bàn phím, đếm xem trong chuỗi có bao nhiêu chữ cái (a–z hoặc A–Z). Vd: Ab12@ thì sẽ hiển thị "Có 2 chữ cái ..."
chuoi = input("Nhập chuỗi bất kỳ: ")
dem_chu_cai = 0
for i in chuoi:
    if i.isalpha(): 
        dem_chu_cai += 1
print(f"Có {dem_chu_cai} chữ cái trong chuỗi.")
