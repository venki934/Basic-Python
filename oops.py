

#init()

class person:
    def __init__(self,name,age,country):
        self.name=name
        self.age=age
        self.country=country
    def greet(self):
        print("hello my name is",self.name)
        print("I'm",self.age)
        print("I'm from",self.country)

p1=person("aju",18,"india")
p2=person("anu",19,"ireland")
print(p1.name,p1.age,p1.country)
print(p2.name,p2.age,p2.country)
p1.greet()
p2.greet()

