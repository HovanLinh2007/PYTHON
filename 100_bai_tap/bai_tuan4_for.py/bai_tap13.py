# Bài 13 Viết chương trình đếm số lượng chữ số của một số nguyên dương.
n = int(input())
dem = 0
while n > 0:
    dem += 1
    n //= 10
print(dem)