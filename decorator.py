

# def multiply_decorator(func):
#     def multiply_num(a,b):
#         result=a*b
#         print("multiplication=",result)
#         return func(a,b)
#     return multiply_num

# @multiply_decorator
# def add_num(a,b):
#     return a+b
# print("addition=",add_num(2,5))



def salary(func):
    def manager(a):
        sal=a*2000
        print("salary of manager",sal)
        return func(a)
    return manager

@salary
def employee(a):
    sal1=a*1000
    print("salary of employee",sal1)

obj=employee(1000)
print(obj)



    
























