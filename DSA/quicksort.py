def quicksort(arr):
    if len(arr) <= 1:
        return arr
    pivot = arr[0]
    left = []
    right = [] 

    for i in arr[1:]:
        if i <= pivot:
            left.append(i)
        else:
            right.append(i)

    return quicksort(left) + [pivot] + quicksort(right)
# main program
arr=[45,23,78,12,89,34]
print("original array: ",arr)

result = quicksort(arr)

print("sorted array: ",result)