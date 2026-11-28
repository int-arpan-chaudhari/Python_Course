def outer(num):
    def inner(x):
        return x **  num
    return inner

a  = outer(2)   
b = outer(3)  

print(a) # a is now a function that squares its input
print(b) # b is now a function that cubes its input

print(a(3))
print(b(3))

""" 
Closer: 
Outer function completes execution and returns the inner function, 
but the inner function still has access to the variables of the outer function. 
This is known as a closure. In this case, 'num' is a free variable that is captured by the inner function 'inner'.
"""