# Sort the following data using merge sort algorithm [28, 17, 44, 5, 10, 81, 11]
def mergesort(arr):
    if len(arr)<=1:
        return arr
    mid=len(arr)//2
    left=arr[:mid]
    right=arr[mid:]

    left = mergesort(left)
    right = mergesort(right)
    return merge(left,right)

def merge(left,right):
    result = []
    i=0
    j=0

    while i < len(left) and j<len(right):
        if left[i] <= right[j]:
            result.append(left[i])
            i+=1
        else:
            result.append(right[j])
            j+=1
    result.extend(left[i:])
    result.extend(right[j:])

    return result 
arr=[28, 17, 44, 5, 10, 81, 11]
print("Original Array: ",arr)
print("Sorted array: ",mergesort(arr))