import random
list = [random.randint(1,100) for i in range(20)]
print(list)
list = [3, 2, 17, 1, 36, 99, 81, 14, 85, 84, 84, 24, 12, 17, 47, 90, 91, 89, 95, 14]
l = list
list1 = list
list2 = list
#Method 1
count = 0
swap = 0

for i in range(20):
    for j in range(20):
        count += 1
        if list[i] < list[j]:
            list[i], list[j] = list[j], list[i]
            swap += 1
print(swap,count, list)
#Mthod 2
list1 = [3, 2, 17, 1, 36, 99, 81, 14, 85, 84, 84, 24, 12, 17, 47, 90, 91, 89, 95, 14]
count = 0
swap = 0

for i in range(20):
    for j in range(i, 20):
        count += 1
        if list1[i] > list1[j]:
            list1[i], list1[j] = list1[j], list1[i]
            swap += 1
print(swap,count, list1)

#Method 3
list2 = [3, 2, 17, 1, 36, 99, 81, 14, 85, 84, 84, 24, 12, 17, 47, 90, 91, 89, 95, 14]
count = 0
swap = 0

for i in range(19):
    for j in range(i + 1, 20):
        if i != j:

            count += 1
            if list2[i] > list2[j]:
                list2[i], list2[j] = list2[j], list2[i]
                swap += 1
print(swap,count, list2)