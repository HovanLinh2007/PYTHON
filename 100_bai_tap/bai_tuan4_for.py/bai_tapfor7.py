# Cho danh sách số. In ra số chẵn; nếu gặp số lẻ đầu tiên thì dừng vòng lặp.
danh_sach = [2,4,6,7,8,9,10]
for i in danh_sach:
    if i % 2 != 0:
        break
    print(i)
    