"""
class person:

    def __init__(self,name,age):
        self.name = name
        self.age = age

    def getage(self):
        return self.age

p1 = person("sonal",10)
p_name = p1.name
print("name = ",p_name)

p_age = p1.getage()
print("name = ",p_age)
"""
#
"""
class person:
    dept = "it"

    def __init__(self,name,age):
        self.name = name
        self.age = age

    def getage(self):
        return self.age

p1 = person("sonal",10)
p_name = p1.name
print("name = ",p_name)

p_age = p1.getage()
print("name = ",p_age)

p_dept = p1.dept
print("dept = ",p_dept)
"""
#
"""
#create a class name-circle
#calculate are by using function
#take radius as an input from useer

class circle:
    radius = int(input("Enter radius:-"))
    def area(self):
        return 3.14* self.radius* self.radius

p1 = circle()
p_area = p1.area()
print("your radius:-",p_area)
"""
# parimeter of circle #error solve you
"""
import math
class circle:
    radius = int(input("Enter radius:-"))
    def area(self):
        return math.pi * self.radius* self.radius

    def circumferance(self):
        return 2 *math.pi * self.radius 
    
p1 = circle()
p_area = p1.area()
print("area of circle:-",p1.area)
p_circumferance = p1.circumferance()
print("your parameter:-",p1.circumferance)
"""
# create a class - course_info
# collegeName
#print- my (course_name) of duration {number}at  {college name}

class course_info:
    collegeName = "soce"

    def __init__(self,name,number):
        self.name = name
        self.number = number

    def showinfo(self):
        print(f"my cource is '{self.name}' of '{self.number} years' of duration at '{self.collegeName}'.")

c1 = course_info("information technology",4)
c1.showinfo()


#
"""
class BankAccount:
    def _init__(self, account_number, balance):
        self. account number = account_number # Private
        self. balance balance # Private

    def deposit(self, amount):
        self. balance + amount

    def get_balance(self):
        return self. balance
# Usage
account = BankAccount("123456789", 5000)
account.deposit (1000)
print(account.get_balance())
# 6000
"""