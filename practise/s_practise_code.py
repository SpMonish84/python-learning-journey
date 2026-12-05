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



# Encapsulation
class BankAccount:
    def __init__(self,name,phone,password):
        self.name = name
        self._phone = phone
        self.__password = password

    def display(self):
        print(f"Name: {self.name}")
        print(f"Name: {self._phone}")
        print(f"Name: {self.__password}")

    def set_password(self, new_password):
        self.__password = new_password
        print("Password Updated...!")

    def get_password(self):
        return self.__password


cust1 = BankAccount("Monish",8867846381,"secret123")
cust1.display()
cust1.name
cust1._phone
# cust1.__password

cust1.set_password("Monish123")
cust1.get_password()



# Abstraction

from abc import ABC, abstractmethod # abc- abstract class method

class fruits:
    @abstractmethod
    def shape(self):
        pass
    
    @abstractmethod
    def color(self):
        pass

    def category(self):
        print("Edible Fruit")


class Mango(fruits):
    def shape(self):
        print("Oval")
    def color(self):
        print("Orangish Red")

    
m = Mango()
m.shape()
m.color()


# Collections Module
# Deque - FIFO


# Named Tuple
from collections import namedtuple

student = namedtuple('Student',["name","age","city"])
s1 = student("Monish",22,"Bengaluru")
print(s1)
print(s1[0])
print(s1.name)

# Ordered Dictionary
from collections import OrderedDict
od = OrderedDict()

od["a"] = 1
od["b"] = 2
od["c"] = 3
print(od)

# Counter

from collections import Counter
c = Counter("aeroplane")
# print(c)

from collections import ChainMap

food = {"milk":100, "chips": 50,"jowar":30}
clothes = {"shirt": 500,"Pants": 800}
electronics = {"Mobile": 15000, "laptop": 60000}

inventory = {**food,**clothes,**electronics}

print(inventory)
inventory = ChainMap(food,clothes,electronics)

inventory["chips"] = 80
print(inventory)
print(food)


# Regular Expressions
import re
text_data = "My ph no +91 8867846381"

phone_no = "[0123456789]"

# ph_no in text data
# for char in text_data:
#     if char.isnumeric():
#         print(char,end = " ")


text = "For technical assistance, contact us at support@helpdesk.com."
email_pat = r"cc[a-zA-Z0-9]{1,}@[a-zA-Z]{1,}.[a-zA-Z]{1,}"
email_result = re.findall(pattern = email_pat, string = text)
print(email_result)

for char in text_data:
    if char.isnumeric():
        print(char,end = " ")

