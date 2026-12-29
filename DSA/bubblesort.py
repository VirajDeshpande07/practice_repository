def Bubble_Sort(arr):
    n = len(arr)
    if len(arr)<=1:
        return arr
    for i in range(n):
        for j in range(n-i-1):
            if arr[j]>arr[j+1]:
                arr[j+1],arr[j]=arr[j],arr[j+1]
    return arr



   
# main program 
arr = [23,45,67,20,1]
print("Original array: ",arr)
print("Sorted Array: ",Bubble_Sort(arr))