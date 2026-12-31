arr = [12,50,30,100,32,68]
def mergesort(arr):
    if len(arr)<=1:
        return arr
   
    mid = len(arr)//2
    left = mergesort(left[:mid])
    right = mergesort(right[mid:])
    i=j=0
    result=[]
    while i<len(left) and j<len(right):
        if left[i]<right[j]:
            result.append(left[i])
            i+=1
        else:
            result.append(right[j])
            j+=1

    result.extend(left[i:])
    result.extend(right[j:])
print("Original array: ",arr)
print("Sorted array: ",mergesort(arr))

