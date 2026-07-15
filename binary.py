import random
list = [random.randint(1,100) for i in range(20)]
print(list)
list.sort()
print(list)
user = int(input('Enter your number you are looking for : '))

def binary_search(low, high):
    middle = (low + high)//2
    if low <= high:
        if list[middle] == user:
            print("found")
            return middle
        elif list[middle] < user:
            return binary_search(middle + 1, high)
        else:
            return binary_search(low, middle - 1)
    else:
        return "Not found "
flag = binary_search(0, 19)
print(flag)
    
#homework
low = 0
high = 19
found = False

while low <= high:
    mid = (low + high) //2
    if list[mid] == user:
        found = True
        print('value found at ', mid)
        break
    elif list[mid] < user:
        low = mid + 1
    elif list[mid] > user:
        high = mid - 1
else:
    print('Value not found')
