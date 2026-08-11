
# Viết chương trình in các số từ 1 đến 20, bỏ qua các số chia hết cho 3.
n = 20
for i in range(1,n+1):
    if i % 3 != 0:
        print(i, end=" ")
