
def Bubble_Sort(arr):
    
    n = len(arr)
    if len(arr)<=1:
        return arr
    for i in range(n):
        for j in range(n-i-1):
            if arr[j]>arr[j+1]:
                arr[j+1],arr[j]=arr[j],arr[j+1]
    return arr

arr=[]
n = int(input('EWnter the number of elemtns: '))
for i in range(n):
    num = int(input('Enter elelmtns : '))
    arr.append(num)
print("Original arrray: ",arr)
print("Sorted arya; ",Bubble_Sort(arr))

key = int(input("Enter element to search: "))
low = 0
high = len(arr)-1
while low <= high: 
    mid = (high+low)//2
    if arr[mid] == key:
        print("Element found at index: ",mid) 
        break
    elif arr[mid] < key:
        low = mid + 1
    else:
        high = mid - 1
      
else:
    print("Element not found")

