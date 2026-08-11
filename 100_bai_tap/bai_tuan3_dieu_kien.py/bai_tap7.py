x = int(input("Nhập số N: "))
if x <=1 :
    print(f"{x} Không phải số nguyên tố")
else:
    for i in range(2, x):
        if x % i == 0:
            print(f"{x} Không phải số nguyên tố")
            break
        else:
            print(f"{x} Là số nguyên tố")


   
