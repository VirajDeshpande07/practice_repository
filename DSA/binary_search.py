arr = [10,20,30,40,50,60,70,80,90]
key = int(input("Enter element to search: "))
low = 0
high = len(arr)-1
while low <= high: 
    mid = (high+low)//2
    if arr[mid] == key:
        print("Element found at index: ",mid) 
    elif arr[mid] < key:
        low = mid + 1
    else:
        high = mid - 1
else:
    print("Element not found")
