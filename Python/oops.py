#OOPS

# class Car:
#     def __init__(self,make,color,model,year):
#         self.make=make
#         self.color=color
#         self.model=model
#         self.year=year
#     def display_info(self):
#         print(f"make: {self.make}, color:{self.color},model: {self.color},year={self.year} ")
# car1=Car("Venano","Red","Lambo","2024")
# car2=Car("ghost","white","RollseRoyce","2025")

# car1.display_info()
# car2.display_info()

# # #without __init__
# class Car:
#     def abc(self,make,color,model,year):
#         self.make=make
#         self.color=color
#         self.model=model
#         self.year=year
#     def display_info(self):
#         print(f"make: {self.make}, color:{self.color},model: {self.color},year={self.year} ")

# car1=Car()
# car1.abc("Venano","Red","Lambo","2024")
# # car1=Car("Venano","Red","Lambo","2024")
# # car2=Car("ghost","white","RollseRoyce","2025")

# car1.display_info()


# class Employee:
#     def __init__(self,name,age,designation):
#         self.name=name
#         self.age=age
#         self.designation=designation
#     def Employee_info(self):
#         print(f"My name is {self.name}. And my age is {self.age}. I am a {self.designation}")
# employee1=Employee("Nijas","23","Python devoloper")
# employee2=Employee("Rinsna C","24","Software developer")

# employee1.Employee_info()
# print(employee1.age)  #direct print attributes

# employee1.age="25"      #change attributes
# employee1.Employee_info()

# employee2.designation="Fullstack developer"
# print(employee2.designation)

#loosely coupled

# class Company:
#     def __init__(self,cname,location):
#         self.cname=cname
#         self.location=location
# class Employee:
#     def __init__(self,name,age,comp:Company):
#         self.name=name
#         self.age=age
#         self.comp=comp

#     def employee_info(self):
#         print(f"name: {self.name}")
#         print(f"Age: {self.age}")
#         print(f"Company Name: {self.comp.cname}")
#         print(f"Location: {self.comp.location}")


# Employee1=Employee("Nijas","23",Company("ABC","New York"))
# Employee1.employee_info()

# #Tightly Coupled

# class Company:
#     def __init__(self,cname,location):
#         self.cname=cname
#         self.location=location
# class Employee:
#     def __init__(self,name,age,cname,location):
#         self.name=name
#         self.age=age
#         self.comp=Company(cname,location)

#     def employee_info(self):
#         print(f"name: {self.name}")
#         print(f"Age: {self.age}")
#         print(f"Company Name: {self.comp.cname}")
#         print(f"Location: {self.comp.location}")


# Employee1=Employee("Nijas","23","ABC","New York")
# Employee1.employee_info()



#Inner class -outer class
# class Employee:
#     class Company:
#         def __init__(self,cname,location):
#             self.cname=cname
#             self.location=location
# # class Employee:
#     def __init__(self,name,age,cname,location):
#         self.name=name
#         self.age=age
#         self.comp=Employee.Company(cname,location)

#     def employee_info(self):
#         print(f"name: {self.name}")
#         print(f"Age: {self.age}")
#         print(f"Company Name: {self.comp.cname}")
#         print(f"Location: {self.comp.location}")


# Employee1=Employee("Nijas","23","ABC","New York")
# Employee1.employee_info()

#class variable

# class Employee:
#     company="ABC Groups"      #class variable
#     @classmethod
#     def change_company_name(cls,new_name):
#         cls.company=new_name
#     def __init__(self,name,position):
#         self.name=name
#         self.position=position
# Emp1=Employee("Rinsna","Python Developer")
# Emp2=Employee("Nijas","Fullstack Developer")

# print(Emp1.company)
# print(Emp2.company)

# print(Emp2.name)

# # Employee.change_company_name="xyz group"
# # print(Employee.company)

# Employee.change_company_name("XYZ groups")
# print(Employee.company)

#static method

# class MathOperaions:
#     @staticmethod
#     def add(a,b):
#         return a+b
# print(MathOperaions.add(3,4))
    

# class Employee:
#     def __init__(self,name,salary):
#         self.name=name   #public attribute
#         self.__salary=salary   #private attribute
#     def display_employee(self):
#         print(f"Name:{self.name}, Salary: {self.__salary}")
#     def update_new_salary(self,newsalary):
#         self.__salary=newsalary
# emp1=(Employee("jhon","50000"))
# emp1.display_employee()

# emp1.update_new_salary("75000")
# emp1.display_employee()

# emp1.name="Alice"
# emp1.display_employee()
# emp1.salary="10k"
# emp1.display_employee

#INHERITANCE

#1.Single Inheritence

# class Animal:
#     def __init__(self,name):
#         self.name=name
#     def speak(self):
#         print(f"{self.name} is make sound")
# class Dog(Animal):
#     def speak(self):
#         print(f"{self.name} is barking")
# dog1=Dog("Buddy")
# dog1.speak()

#2.Multiple inheritence

# class Engine:
#     def start_engine(self):
#         print("Engine started")
# class wheels:
#     def rotate(self):
#         print("wheels are rotating")
# class Car(Engine,wheels):
#     def drive(self):
#         print("Car is driving")
# car=Car()
# car.start_engine()
# car.rotate()
# car.drive()

#3.heirarchical inheritence

# class Animal:
#     def speak(self):
#         print("Animals are speaking")
# class Dog(Animal):
#     def speak(self):
#         print("Dogs are barking")
# class Cat(Animal):
#     def speak(self):
#         print("Cats are meowing")
# dog=Dog()
# cat=Cat()
# dog.speak()  #method overriding
# cat.speak()


#method overriding
# class Animal:
#     def speak(self):
#         print("Animals are speaking")
# class Dog(Animal):
#     def speak(self):
#         print("Dogs are barking")
# class Cat(Animal):
#     def speak(self):
#         print("Cats are meowing")
# animals=[Dog(),Cat()]
# for animal in animals:
#     animal.speak()

#duck typing

# class Dog:
#     def speak(self):
#         print(" barking")
# class Cat:
#     def speak(self):
#         print(" meowing")
# class Cow:
#     def moo(self):
#         print("moow")
# def make_noise(animal):
#     try:
#         animal.speak()
#     except AttributeError:
#         print("Animals does not speak")
# dog=Dog()
# cat=Cat()
# make_noise(dog)
# make_noise(cat)

#Abstraction
from abc import ABC ,abstractmethod
class Shape(ABC):
    @abstractmethod
    def area(self):     #every class must include this method
        pass
class Rectangle(Shape):
    def __init__(self,width,height):
        self.width=width
        self.height=height
    def area(self):    #neccessary
        return self.width*self.height
class Circle(Shape):
    def __init__(self,radius):
        self.radius=radius
    def area(self):     #neccessary
        return 3.14 * self.radius**2

ret=Rectangle(10,20)
print(ret.area())
per=Circle(5)
print(per.area())