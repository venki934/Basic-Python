
from abc import ABC


class shape(ABC):

    def area(self):
        pass

    def perimeter(self):
        pass

class circle(shape):
    def __init__(self,radius):
        self.radius=radius

    def area(self):
        return 3.14 * self.radius*self.radius
    def perimeter(self):
        return 2*(3.14*self.radius*self.radius)
    
class rectangle(shape):
    def __init__(self,height,width):
        self.height=height
        self.width=width

    def area(self):
        return self.height*self.width
    
    def perimeter(self):
        return 2*(self.width+self.height)
    
circle=circle(5)
rectangle=rectangle(4,6)

print("circle area=",circle.area())
print("circle perimeter=",circle.perimeter())
print("rectangle area=",rectangle.area())
print("rectangle perimeter=",rectangle.perimeter())







class vehicle:
    def start(self):
        pass
class car(vehicle):
    def start(self):
        print("car start with key")
class bike(vehicle):
    def start(self):
        print("bike start with self button")
c=car()
b=bike()

c.start()
b.start()
