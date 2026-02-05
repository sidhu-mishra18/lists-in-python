#You are given a list arr that contains integers. You need to return average of the non negative integers.

arr = [1,2,3,4,5,6,-1,-3,-5]
summ=0
count = 0
for i in arr:
    if i>=0:
        summ+=i
        count+=1
avg = summ/count
print(avg)

