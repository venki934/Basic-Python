#default argument

# def add_num(a=5,b=6):
#     sum=a+b
#     print("sum=",sum)

# add_num(9,5)

#key argument

# def display_info(first_name,last_name):
#     name=input("first_name:",first_name)
#     print("second_name:",last_name)

# display_info(first_name="chotta",last_name="bheem")
    

#Arbitary function

# def find_sum(*numbers):
#     result=0
#     for num in numbers:
#         result=result+num
#     print("sum",result)
# find_sum(4,8)

#to find square of rectangle

# def find_square(len,ber):
#      result=len*ber
#      print("lenth=",len)
#      print("breadth=",ber)
#      print("square of rectangle=",result)



# find_square(6,10)

#practice

# list1=["apple","orange","grapes"]

# print(set(list1))


# set1={"apple","orange","kiwi","grapes"}
# set2={"watermelon","kiwi","orange","papaya"}
# set3={"lemon","kiwi","guava","orange"}

# set4=set1.intersection(set2,set3)
# print(set4)

# def stud_detail(name,age,school):
#  print("name =",name)
#  print("age=",age)
#  print("school=",school)

# stud_detail("arjun",44,"spectrum")


# lamda function


# x = lambda a,b : a*b
# print(x(5,8))

num=[1,2,3,4,5,6,7,8,9,10]
# doubled=list(map(lambda x:x*2,num))
# print(doubled)


# odd=list(filter(lambda x:x%2!=0,num))
# print(odd)