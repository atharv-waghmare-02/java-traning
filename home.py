# 1.create a class name as dog send its name and breadas parameter to  5 objects of dog class and print values.
"""
class dog:

    def __init__(self,name,breed):
        self.name = name
        self.breed = breed

    def getdoginfo(self):
        print(f"the dog name is{self.name} and it's breed is {self.breed}.")

d1 = dog("Bruno","golden retriver")
d1.getdoginfo()
d2 = dog("rocky","german shepherd")
d2.getdoginfo()
d3 = dog("max","ladredor retriever")
d3.getdoginfo()
d4 = dog("shadow","siberian husky")
d4.getdoginfo()
d5 = dog("coco","beagle")
d5.getdoginfo()
"""

# creat a class car.
class car:

    def __init__(self,name,brand,colour,year):
        self.name = name
        self.brand = brand
        self.colour = colour
        self.year = year

    def getcarinfo(self):
        print(f"the car name is{self.name} ")
        print(f" it's brand is {self.brand}")
        print(f" it's colour is {self.colour}")
        print(f" it's year is {self.year}")

        if self.year <= 2000:
            print("it need to scrapyard.")
        else:
            print("your car is in perfect condition quality condition.")
#c1 = car("gl-class","mercedes","white",2000)
#c1.getcarinfo()
c2 = car("rocky","corvette","black",2006)
c2.getcarinfo()