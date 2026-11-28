a = 10 # Global variable 'a' is defined here

def my_fun():
    
    a = 15 # Local variable 'a' is defined here, which shadows the global variable 'a'
    print(f"Inside my_fun, a = {a}")

    b = 10

my_fun()

print(f"Outside my_fun, a = {a}")

# print(f"Outside my_fun, b = {b}") # This will raise a NameError because 'b' is not defined in the global scope


def my_fun():

    global a
    print(f"Global variable inside my_fun, a = {a}")
    # Without the 'global' keyword, this would refer to the local variable 'a' and we would get an UnboundLocalError if we tried to access it before assignment.
    
    a = 15 # Local variable 'a' is defined here, which shadows the global variable 'a'

    print(f"Inside my_fun, a = {a}")


my_fun()

print(f"Outside my_fun, a = {a}")