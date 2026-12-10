# Creating a custom package with multiple modules

import os

os.makedirs("mypackage", exist_ok=True)

with open("mypackage/__init__.py", "w") as f:
    f.write("")

with open("mypackage/addition.py", "w") as f:
    f.write("def add(a, b):\n    print('Sum:', a + b)\n")

with open("mypackage/subtraction.py", "w") as f:
    f.write("def subtract(a, b):\n    print('Difference:', a - b)\n")

# Importing modules from the package
from mypackage import addition, subtraction

addition.add(10, 5)
subtraction.subtract(10, 5)
