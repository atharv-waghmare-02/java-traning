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