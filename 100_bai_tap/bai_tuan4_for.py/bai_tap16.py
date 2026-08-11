
# Bài 16 Viết chương trình đếm số lượng số chẵn và số lẻ trong một danh sách.
danh_sach = [1,2,3,5,6,7,8,9]
chan = 0
le =  0
for i in danh_sach:
    if i % 2 ==0:
        chan +=1
    else:
        le+=1
print("số chẵn:",chan)
print("số lẽ :",le )