# Cho danh sách số nguyên. In ra từng số; nếu số âm thì bỏ qua, nếu số bằng 0 thì dừng vòng lặp.
danh_sach = [2,3,5,-5,0,9,-2,10]
for i in danh_sach:
    if i < 0:
        continue
    if i == 0:
        break
    print(i)