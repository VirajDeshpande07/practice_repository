arr = [10,20,25,30,35,50]
n = len(arr)
key = int(input("Enter the element you want to search: "))

for i in range(n):
    if arr[i]==key:
        print("Element found at index: ",i)
        break
else:
    print("No element found ") 