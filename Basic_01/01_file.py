x = 5
y = x

print("Value of x:", x)
print("Value of y:", y)

x = 10

print("After changing x:")
print("Value of x:", x)
print("Value of y:", y)

"""
Value of x: 5
Value of y: 5
After changing x:
Value of x: 10
Value of y: 5
"""


list1 = [1,2,3]
list2 = list1  # Point to the same list object(reference)

list3 = [1,2,3]  # Create a new list object

print("list1:", list1)
print("list2:", list2)

list1.append(4)

print("After appending to list1:")
print("list1:", list1)
print("list2:", list2)  

list1[0] = 10

print("After changing the first element of list1:")
print("list1:", list1)
print("list2:", list2)