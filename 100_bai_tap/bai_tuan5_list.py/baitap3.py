#  Câu 3. Duyệt qua từng số trong danh sách, nếu số <5 hiển thị "Small",
# nếu >=5 và <=10 thì hiển thị "Medium", ngược lại hiển thị "Large"
a = [5, 12, -2, -50, 7, 20, 3, -1]
for i in a:
    if i <5:
        print(f"Small")
    elif 5>= i <=10:
        print("Medium")
    else:
        print("Large")