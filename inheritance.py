class animal:
    def speak(self):
        print("animal makes a sound")
class dog(animal):
         def speak(self):
             print("barks")
class cat(animal):
    def speak(self):
        print("meow")
d=dog()
c=cat()
d.speak()
c.speak()