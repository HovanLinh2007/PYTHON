
# Bài 22 Viết chương trình tìm tất cả các số chia hết cho 3 nhưng không chia hết cho 5 trong đoạn từ 1 đến 100.
n = 1
while n < 100:
    if n % 3 == 0 and n % 5 !=0:
        print(f"Số chia hết 3 và không chia hết 5: {n}")   
    n +=1

    

