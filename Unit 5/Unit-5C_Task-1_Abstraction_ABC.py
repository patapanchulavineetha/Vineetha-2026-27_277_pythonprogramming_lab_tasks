from abc import ABC, abstractmethod

class Shape(ABC):
    @abstractmethod
    def area(self):
        pass

class Rectangle(Shape):
    def area(self):
        print("Area of Rectangle:", 10 * 5)

obj = Rectangle()
obj.area()
