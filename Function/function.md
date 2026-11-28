### 1. What is a Function?
- A function is a reusable block of code that performs a specific task.
- It helps avoid code repetition.
- In Python, we define a function using the def keyword.
- A function executes when we call it.

```python
def greet():
    print("Hello World")

greet()
```

### 2. Pass by Value vs Pass by Reference
Pass by Value:
- A copy of the value is passed to the function.
- Changes inside the function do not affect the original variable.

Pass by Reference:
- A reference to the original object is passed.
- Changes to a mutable object can affect the original object.

Important: Python uses Pass by Object Reference (also called Call by Sharing).

```python
def change(x):
    x.append(4)
    a = [1, 2, 3]

change(a)
print(a)
```
- Mutable objects (list, dict, set): Can be modified inside a function.
- Immutable objects (int, float, str, tuple): Cannot be modified in place.

### 3. What is an Argument?
- An argument is a value passed to a function when calling it.
- Parameters are variables defined in the function declaration.
- Arguments are actual values supplied during the function call.

```python
def add(a, b):  # a, b = Parameters    
    print(a + b)
    
add(10, 20) # 10, 20 = Arguments
```



### 4. Types of Arguments in Python
1. Positional Arguments
- Values are assigned based on their position.
```python
def add(a, b):    
    print(a + b)
    
add(10, 20)
```



2. Keyword Arguments
- Values are passed using parameter names.
- Order does not matter.

```python
def student(name, age):    
    print(name, age)

student(age=22, name="Arpan")
```


3. Default Arguments
- Parameters have default values.
- If no argument is provided, the default value is used.

```python
def greet(name="User"):    
    print("Hello", name)
    
greet()         
greet("Arpan")
```


4. Variable-Length Positional Arguments (*args)
- Used when we don't know how many positional arguments will be passed.
- Stores arguments in a tuple.

```python
def add(*args):    
    print(args)
    
add(10, 20, 30, 40)
```



5. Variable-Length Keyword Arguments (**kwargs)
- Used when we don't know how many keyword arguments will be passed.
- Stores arguments in a dictionary.
```python
def student(**kwargs):    
    print(kwargs)
    
student(name="Arpan", age=22, city="Ahmedabad")