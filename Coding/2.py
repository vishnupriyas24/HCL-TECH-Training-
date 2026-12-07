arr = [1,2,3,4,5,6,7]
k = 3
n = len(arr)
k = k % n
arr.reverse()
arr[:k] = reversed(arr[:k])
arr[k:] = reversed(arr[k:])
print(arr)