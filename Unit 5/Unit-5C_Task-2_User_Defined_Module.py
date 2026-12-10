# Creating a user-defined module

import types

mymodule = types.ModuleType("mymodule")

def greet():
    print("Hello, Welcome to Python!")

def add(a, b):
    print("Sum:", a + b)

mymodule.greet = greet
mymodule.add = add

# Importing and using the module
mymodule.greet()
mymodule.add(10, 20)
