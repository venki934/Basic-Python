import math

# class shape:
#     def area(self):
#         pass

# class circle(shape):
#     def __init__(self,radius):
#         self.radius=radius
        
#     def area(self):
#         return math.pi*self.radius**2
    

# class rectangle(shape):
#     def __init__(self,height,width):
#         self.height=height
#         self.width=width

#     def area(self):
#         return self.height*self.width
    
# circle=circle(5)
# rectangle=rectangle(10,5)

# print("area of circle=",circle.area())
# print("area of rectangle=",rectangle.area())



class employee:
    def __init__(self,name,base_salary):
        self.name1=name
        self.base_salary=base_salary
class manager(employee):
    def calculate_salary(self):
        return self.base_salary+5000

class developer(employee):
    def calculate_salary(self):
        return self.base_salary+1000
    
m=manager("alis",50000)
d=developer("ron",20000)

print("manager salary=",d.calculate_salary())
print("developer salary=",m.calculate_salary())