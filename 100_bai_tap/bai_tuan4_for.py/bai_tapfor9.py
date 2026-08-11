# Viết chương trình duyệt các số từ 1 đến 100:
# •        In số bình thường
# •        Nếu số chia hết cho 10: in "STOP" và dừng vòng lặp
# •        Nếu số chia hết cho 7: bỏ qua số 
for i in range(1,100):
    if i % 10 == 0:
        print("STOP")
        break
    if i % 7 ==0:
        continue
    else:
        print(i)
