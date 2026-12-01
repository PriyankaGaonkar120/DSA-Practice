arr=[10, 5, 20, 8, 15]
first=float("-inf")
for i in range(len(arr)):
    if arr[i]>first:
        first=arr[i]
print(first)