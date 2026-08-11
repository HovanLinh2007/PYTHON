# Cho danh sách số. Với mỗi số:
# •        Nếu số âm: không xử lý gì (dùng pass)
# •        Nếu số bằng 0: dừng vòng lặp
# •        Nếu số dương: in số đó

danh_sanh = [2,3,4,5,0,6,7,8,9,90]
for i in danh_sanh:
    if i < 0:
        pass
    elif i == 0:
        break
    else:
        print(i)