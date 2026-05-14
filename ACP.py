Set1 = {1, 2, 3, 4, 5} 
Set2 = {1, 5, 6, 7, 8, 9}
Set3 = {'blue', 'green'} 
Set4 = {'blue', 'yellow'}

result_method1 = Set1.symmetric_difference(Set2)
result_method2 = Set3.symmetric_difference(Set4)

print("Set 1: ",Set2)
print("Set 2: ",Set1)
print("Set 3: ",Set3)
print("Set 4: ",Set4)
print(f"Symmetric Difference between Set 1 and Set 2 is: ", result_method1)

print(f"Symmetric Difference between Set 3 and Set 4 is: ", result_method2)