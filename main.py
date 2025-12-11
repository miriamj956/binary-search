L = [5, 7, 9, 13, 27, 35, 39]

len = 7
low = 0
high = 6
search = int(input("Enter the number you are searching for: "))

while low <= high: 
    mid = int((low + high) / 2)
    if L[mid] == search: 
        print("Your number is in the list!")
        break
    elif L[mid] > search:
        high = mid - 1
    elif L[mid] < search:
        low = mid + 1
else:
    print("Your number is not in the list")
        

