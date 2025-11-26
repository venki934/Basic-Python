

# x=int(input("enter a number"))
# if x%2==0:
#     print("its even number")
# else:
#     print("its odd number")

# string=str(input("enter a string"))
# print("the string is",string)
# string2=[x for x in string if "vowels" not in x]
# print(string2)


# num=[1,2,3,4,5,6]
# x=list(map(lambda x:x*2,num))
# print(x)

# x=str(input("enter a string"))
# reversed_x=x[::-1]
# print(reversed_x)

# len=int(input("enter the length of rectangle"))
# bre=int(input("enter the breadth of rectangle"))
# area=len*bre
# perimeter=2*(len+bre)
# print("area of rectangle=",area)
# print("perimetr of rectangle",perimeter)

# num=int(input("enter a number"))
# for i in range(1,11):
#     x=num*i
#     print(f"{num}*{i}={x}")
#     i+=1


# x=str(input("enter a string"))
# c=x.count("a")
# print("a in this string",c)
# d=x.count("e")
# print("e in this string",d)
# e=x.count("i")
# print("i in this string",e)
# i=x.count("o")
# print("o in this string",i)
# o=x.count("u")
# print("u in this string",o)

# for i in range(1,11):
#     print(i)
#     i+=1

# total=0
# for i in range(101,201):
#     if i%7==0:
#         print("numbers=",i)
#         total+=i
#         i+=1
#         print(total)

# num=(input("enter a number: "))
# print(type(num))


# with open("newfile.txt","w")as n:
#     n.write("hello!welcome to python\nhave a nice day for all of you\nthanks for coming")

# # with open("newfile.txt","r")as r:
#     # print(r.readline(10))  
#     # print(r.read())

# with open("newfile.txt","a")as a:
#     a.write("thank you")



class string1:
    def __init__(self,name):
        self.name=name
    def upper_name(self):
        print(self.name.upper())
        
    

obj=string1(input("enter a name:"))

print(obj.name)
obj.upper_name()