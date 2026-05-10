import array as arr
a=arr.array("i",[1,3,5,3,7,9,3])
count=0
for i in a:
    if i==3:
        count+=1
print("The number of times that 3 occurs is",count)
a.reverse()
print(a)