# Multiple Inheritance

class Father:
    def show_father(self):
        print("This is Father class")

class Mother:
    def show_mother(self):
        print("This is Mother class")

class Child(Father, Mother):
    def show_child(self):
        print("This is Child class")

obj = Child()
obj.show_father()
obj.show_mother()
obj.show_child()


# Multilevel Inheritance

class Grandparent:
    def display(self):
        print("This is Grandparent class")

class Parent(Grandparent):
    def show(self):
        print("This is Parent class")

class Student(Parent):
    def details(self):
        print("This is Student class")

s = Student()
s.display()
s.show()
s.details()
