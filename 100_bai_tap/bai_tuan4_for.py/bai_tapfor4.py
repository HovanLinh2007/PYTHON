# Cho danh sách điểm. In ra "Đạt" nếu điểm ≥ 5, "Không đạt" nếu điểm < 5. Nếu điểm bằng -1 thì bỏ qua (coi như dữ liệu lỗi).
danh_sach = [10,5,6,7,8,9]
for i in danh_sach:
    if i >= 5:
        print(f"{i} Dat")
    elif 1 <=i <=5:
        print(f"{i}Khong dat")
    else:
        continue
# hoac 
danh_sach = [10, 5, 6, 7, 8, 9, -1, 3]

for i in danh_sach:
    if i == -1:
        continue  # bỏ qua điểm lỗi
    elif i >= 5:
        print(f"{i} Dat")
    else:
        print(f"{i} Khong dat")
