# "Bài 1 – Nhập 1 chuỗi từ bàn phím, không dùng hàm len(). Hãy dùng vòng for để duyệt và đếm số lượng kí tự có trong chuỗi vừa nhập
# "
s = input("Nhập chuỗi: ")
dem = 0
for i in s:
    dem += 1
print("Số ký tự trong chuỗi là:", dem)
