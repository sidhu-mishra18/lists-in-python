#You are given a number k and a list arr[] that contains integers. You need to return list of numbers that are less than k.

arr = [1,2,3,4,5,6,6,8,9,30]
k=3
for i in arr:
    if i < k:
        print(i,end = " ")
