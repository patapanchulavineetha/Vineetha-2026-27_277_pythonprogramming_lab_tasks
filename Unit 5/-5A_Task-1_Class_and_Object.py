class Student:
    def __init__(self, name, age):
        self.name = name
        self.age = age

    def display(self):
        print("Name:", self.name)
        print("Age:", self.age)


# Creating an object
s1 = Student("Vineetha", 18)

# Accessing attributes
print("Student Name:", s1.name)
print("Student Age:", s1.age)

# Accessing method
s1.display()
