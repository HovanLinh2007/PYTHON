# Bài 14 Viết chương trình tính tổng các chữ số của một số nguyên.
n = int(input())
tong = 0
while n > 0:
    tong = tong + n % 10
    n = n // 10
print(tong)
