# Viết chương trình in các số từ 1 đến 50 và dừng lại khi gặp số chia hết cho 7 đầu tiên.
n = 50
for i in range(1,n+1):
    if i % 7 == 0:
        break
    print(i)