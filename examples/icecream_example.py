from icecream import ic

# Enable ic for debugging (it's enabled by default)
# ic.enable()

def complex_function(a, b):
    result = a + b
    ic(result) # Automatically prints variable name and value
    return result

data = {"id": 1, "status": "active", "items": [1, 2, 3]}
ic(data) # Prints the variable name and its content

x = 10
y = 20
ic(x, y) # Can print multiple variables

complex_function(5, 7)
complex_function("hello ", "world")

class MyClass:
    def __init__(self, name):
        self.name = name

obj = MyClass("TestObject")
ic(obj.name)