# N = 9//3
# print(N)
# Câu 1. 
a = [2, 4, 6, 8]
b = [1, 3, 5, 7]
for i in range(len(a)):
    if b[i] == 5:
        break
    if b[i] % 2 == 1:
        a[i] = b[i]
print(a)

x = [1, 2, 3, 4, 5]
y = [5, 4, 3, 2, 1]

for i in range(len(x)):
    if y[i] < 3:
        continue
    x[i] = y[i]

print(x)
a = [10, 20, 30, 40]
b = [1, 2, 3, 4]

for i in range(len(a)):
    if b[i] == 3:
        pass
    else:
        a[i] = a[i] + b[i]

print(a)
list1 = [5, 6, 7, 8]
list2 = [2, 4, 1, 3]

for i in range(len(list1)):
    if list2[i] == 1:
        break
    list1[i] = list1[i] * list2[i]

print(list1)
a = [1, 3, 5, 7, 9]
b = [2, 4, 6, 8, 10]

for i in range(len(a)):
    if b[i] % 4 == 0:
        continue
    a[i] = a[i] + b[i]

print(a)

x = [0, 1, 2, 3, 4]
y = [5, 4, 3, 2, 1]

for i in range(len(x)):
    if x[i] == y[i]:
        pass
    elif x[i] > y[i]:
        x[i] = 0
    else:
        x[i] = y[i]

print(x)
a = [2, 4, 6, 8]
b = [3, 6, 9, 12]

for i in range(len(a)):
    if b[i] % 3 != 0:
        continue
    if b[i] > 10:
        break
    a[i] = b[i]

print(a)
list1 = [1, 2, 3, 4, 5]
list2 = [5, 4, 3, 2, 1]

for i in range(len(list1)):
    if list1[i] + list2[i] > 6:
        list1[i] = 0
    else:
        pass

print(list1)
a = [10, 20, 30, 40, 50]
b = [1, 2, 3, 4, 5]

for i in range(len(a)):
    if b[i] == 4:
        break
    if a[i] % 20 == 0:
        continue
    a[i] = a[i] + b[i]

print(a)
x = [3, 6, 9, 12]
y = [1, 2, 3, 4]

for i in range(len(x)):
    if y[i] == 3:
        x[i] = x[i] * 2
    elif y[i] == 4:
        break
    else:
        continue

print(x)
list1 = [1, 4, 2, 3, 8, 4, 5, 9] 
list2 = [4, 10, 5, 7, 3, 3, 2, 1] 
for i in range (len(list1)): 
    if list2[i] == 1: 
        break 
    elif (list2[i] %2 == 1): 
       list1[i] = list2[i] 
print(list1) 
list1 = list1 + list2 
print(list1)




