def bubble(arr):
    n = len(arr)
    if len(arr) <= 1 :
        return arr
    for i in range (n):
        for j in range(n-1-i):
            if arr[j] > arr[j+1]:
                arr[j],arr[j+1] = arr[j+1],arr[j]
    return arr 
    

def binary(arr,key):
    low = 0
    high = len(arr)-1
    while low <= high:
        mid =(low+high)//2
        if  arr[mid] == key:
            return mid 
        elif key<arr[mid]:
            high = mid -1
        else:
            low = mid + 1

    return -1 
arr = [1,2,3,4,5]
key = 3
print("Binary search:",binary(arr,key))