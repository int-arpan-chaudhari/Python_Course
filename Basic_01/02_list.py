# List [] :- Mutable, ordered collection of items and allows duplicate values.

my_list = [1, 2, 3, 4, 5]


my_list.append(6) 

my_list.insert(0, 0)

my_list.extend([7,8,9])

print(my_list)  


# append :- append only adds a single element to the end of the list.
# extend :- while extend adds multiple elements from an iterable (like another list) to the end of the list.


list1 = [1,2,3]

list2 = list1

list3 = [1,2,3]


print(list1 == list2) # True, == check for equality of values
print(list1 is list2) # True, is check for identity (whether both variables point to the same object in memory)

print(list1 == list3) # True, == check for equality of values
print(list1 is list3) # False, is check for identity (whether both variables point to the same object in memory)