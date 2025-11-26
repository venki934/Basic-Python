
# class person:
#     def __init__(self,fname,lname):
#         self.fname=fname
#         self.lname=lname

#     def printname(self):
#         print(self.fname,self.lname)

# class student(person):
#     def __init__(self,fname,lname,year):
#         super().__init__(fname,lname)
#         self.graduationyear=year

# x=student("mike","olsen",2017)
# x.printname()
# print("welcome",self.fname,self.lname,"to the year of",self.graduationyear)


# class Person:
#   def __init__(self, fname, lname):
#     self.firstname = fname
#     self.lastname = lname

# class Student(Person):
#   def __init__(self, fname, lname, year):
#     super().__init__(fname, lname)
#     self.year1 = year

# obj=Student("lilly","george",3464)
# obj1=Person("lihfuhfy","dfhgeyf")

# print(obj.firstname,obj.lastname,obj.year1)
# print(obj1.firstname,obj1.lastname)

  

# class employee:
#     def __init__(self,name,age):
#         self.fullname=name
#         self.age=age

# class fun(employee):
#     def __init__(self,name,age,email):
#         self.email=email
#         super().__init__(name,age)
# obj=fun("lilly",19,"lilly345@gamil.com")
# obj1=employee("arjun",89)

# print(obj.fullname,obj.age,obj.email)
# print(obj1.fullname,obj1.age)




class vehicle:
  def __init__(self,brand,model,year):
    self.brand=brand
    self.model=model
    self.year=year



c=vehicle("porshe","RS911",1999)
print(c.brand,c.model,c.year)