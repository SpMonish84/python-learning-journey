# OOPs Concepts
# classes and objects

class Car:
    def __init__(self,name,year,color,speed_limit):
        self.Name = name
        self.year = year
        self.color = color
        self.speed_limit = speed_limit

    # methods
    def is_supercar(self):
        if self.speed_limit > 200:
            print("Its a Super Car")
        else:
            print("Its not a Super Car")

    def display(self):
        print(f"{self.Name} ({self.year}) - {self.color}")




Bmw = Car(name = " BMW GTR M3",year = 2017, color = "Blue and White", speed_limit = 340)
print(Bmw.Name)
print(Bmw.year)
print(Bmw.color)
print(Bmw.speed_limit)
Bmw.is_supercar()
Bmw.display()



balance = 1000
def calculator(x,y):
    res = x+y
    print(res)
    global balance 
    balance = 2000
    print(balance)

print(balance)
# print(res)
calculator(10,20)




# Inheritance

class Parent:
    def get_mobile(self): # instance method
        print("Samsung Edge")

class child(Parent):
    def get_bike(self):
        print("Duke 350")


c1 = child()
c1.get_bike()
c1.get_mobile()


# Polymorphism

class Parent:
    def car(self):
        print("Maruthi 800")

    def land(self):
        print("Agricultural land")

class Child(Parent):
    def car(self):
        print("Modified Maruthi 800")
    def land(self):
        print("Apartment")

c = Child()
c.car()
c.land()

p = Parent()
p.land()
p.car()