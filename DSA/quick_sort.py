def quicksort(arr):
    if len(arr)<=1:
        return arr
    pivot=arr[0]
    left=[]
    right=[]

    for i in arr[1:]:
        if i<=pivot:
            left.append(i)
        else:
            right.append(i)
    return quicksort(left)+[pivot]+quicksort(right)
n = int(input('Enter your n: '))
l = []
print('Enter your elements: ')
for i in range(n):
    i = int(input())
    l.append(i)
print("Original array: ",l)
print("Sorted array:",quicksort(l))