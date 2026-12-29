# def quicksort(arr):
#     if len(arr) <= 1:
#         return arr
#     pivot = arr[0]
#     left = []
#     right = []

#     for i in arr[1:]:
#         if i<=pivot:
#             left.append(i)
#         else:
#             right.append(i)

#     return quicksort(left) + [pivot] + quicksort(right)
# # main program 
# arr = []
# n = int(input("Enter number of elements : "))

# for i in range(n):
#     num = int(input("Elements of the array: "))
#     arr.append(num)

# print("Origina array: ",arr)
# result = quicksort(arr)
# print("Sorted Array: ",result)

# pre defined 

def quicksort(arr):
   if len(arr)<=1:
       return arr
   pivot = arr[0]
   left = []
   right = []
   for i in arr[1:]:
       if i<pivot:
           left.append(i)
       else:
           right.append(i)
   return quicksort(left) + [pivot] + quicksort(right)
  
# main program 
arr = []
n = int(input("Enter no of elements in the array: "))
for i in range(n):
    num = int(input("Enter elements to enter in the array: "))
    arr.append(num)

print("original array: ",arr)
print("Sorted Array: ",quicksort(arr))