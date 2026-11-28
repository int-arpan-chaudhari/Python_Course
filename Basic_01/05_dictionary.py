# Dictionary {} : Mutable, unordered collection of key-value pairs.
#￼ keys do not allow duplicate values, but values can be duplicated.
# No indexing or slicing is allowed in dictionary.Accessing of values is done through keys.


d = {'name': 'Arpan', 'age': 22, 'city': 'Patan'}

print(d)

# create dictionary using dict() constructor

d2 = dict(name='Ayush', age=25, city='Ahmedabad')

print(d2)


# Make dictionary with help of list and tuple

tup = (1,2)

d = {tup : 30}

d1 = {30 : tup}

print(d)
print(d1)

list = [1,2]

d2 = {list : 30}
d3 = {30 : list}

print(d2)
print(d3)

""" 
Output:
{(1, 2): 30}
{30: (1, 2)}
TypeError: cannot use 'list' as a dict key (unhashable type: 'list')
{30 : [1, 2]}


Dictionary values can be anything (list, tuple, etc.)
So list t & tuple t is allowed as a value

Dictionary keys must be hashable (immutable)
List is: Mutable & Not hashable
So Python does NOT allow it as a key.
"""