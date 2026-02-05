#Given an array of positive integers arr[], return the second largest element from the array. If the second largest element doesn't exist then return -1.

arr = [1,2,3,4,5,6,7,4,0]
x = max(arr)
temp = x
arr.remove(x)
z = max(arr)
if z == temp:
    print("-1")
else:
    print(z)