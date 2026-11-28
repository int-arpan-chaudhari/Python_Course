# lambda argument : expression

# one arguments
square = lambda x: x * x
print(square(5))

# Multiple arguments
add = lambda x, y: x + y
print(add(45, 50))

# Conditional expression
check = lambda n: "even" if n % 2 == 0 else "odd"
print(check(10))


# With map()

n = [1, 2, 3, 4, 5]
square = list(map(lambda x: x * x, n))
print(square)

even = list(map(lambda n: n % 2 == 0, n))
print(even)

# With filter()
even = list(filter(lambda x: x % 2 == 0, n))
print(even)

# With reduce()
from functools import reduce

sum = reduce(lambda x, y: x + y, n)
print(sum)

# With sorted()
students = [("Amit", 80), ("Rahul", 60), ("Jay", 90)]

result = sorted(students , key = lambda x : x[0]) # on keys
print(result)

result = sorted(students , key = lambda x : x[1]) # on values
print(result)