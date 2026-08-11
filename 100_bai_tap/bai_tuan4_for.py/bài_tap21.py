# Bài 21 Viết chương trình in bảng cửu chương từ 1 đến 9 bằng vòng lặp lồng nhau.
for i in range(2,10):
    print(f" Bảng cửu chương :{i} ")
    for j in range(1,11):
        print(f"{i} * {j} = {j*i}")
