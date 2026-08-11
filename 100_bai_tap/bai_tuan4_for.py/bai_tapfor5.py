# Viết chương trình in các số từ 1 đến 100. Nếu số chia hết cho 5 thì không in gì, nhưng vòng lặp vẫn tiếp tục.
n = 100
for i in range(1,n):
    if i % 5 != 0:
        print(i)
# hoac
for i in range(1, 101):
    if i % 5 == 0:
        continue  # bỏ qua số chia hết cho 5
    print(i)
