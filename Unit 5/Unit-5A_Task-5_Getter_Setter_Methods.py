class Student:
    def __init__(self):
        self.__name = "Vineetha"

    def get_name(self):
        return self.__name

    def set_name(self, name):
        self.__name = name


s1 = Student()

print("Name:", s1.get_name())

s1.set_name("Anusha")

print("Updated Name:", s1.get_name())
