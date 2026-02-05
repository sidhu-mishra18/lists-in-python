#Given an array, arr of positive integers. Find the third largest element in it. Return -1 if the third largest element is not found.

arr = [1,2,3,4,5,6,7,4,0]
temp = list(set(arr))
temp.sort()
if len(temp) <3:
    print("-1")
else:
    print(temp[-3])