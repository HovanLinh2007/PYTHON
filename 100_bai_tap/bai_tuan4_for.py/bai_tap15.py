
numbers = [2,1,5,6,8,9,10,234,567,998,55,999]
max_num = numbers[0]
for i in range(1, len(numbers)):
    if numbers[i] > max_num:
        max_num = numbers[i]

print("Số lớn nhất của list là:", max_num)

