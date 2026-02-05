#You are given a list numbers that contains integers. You need to return two lists, one of even numbers and other of odd numbers.

arr=[1,2,4,5,3,6,7,8,9]
even = []
odd = []
for i in arr:
    if i%2==0:
        even.append(i)
    else:
        odd.append(i)
print(even)
print(odd)
