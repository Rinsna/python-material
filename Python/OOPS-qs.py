1.
# class Student:
#     def __init__(self,name,marks):
#         self.name=name
#         self.marks=marks
#     def display_grade(self):
#         if self.marks >= 90 :
#             print(f" {self.name}: Grade A")
#         elif self.marks >= 75 and self.marks < 90 :
#             print(f" {self.name}: Grade B")
#         elif self.marks>= 50 and self.marks < 75 :
#             print(f" {self.name}: Grade C")
#         elif self.marks < 50 :
#             print(f"{self.name}: Fail")
# s1=Student("Nijas",90)
# s2=Student("Rinsna",70)
# s1.display_grade()
# s2.display_grade()


# #2.
# class  BankAccount:
#     def __init__(self,owner,balance):
#         self.owner=owner
#         self.__balance=balance
#     def deposite(self,amount):
#         self.amount=amount
#         print(f"Deposited Rs {self.amount}")
#         if self.amount >0:
#             self.__balance +=self.amount
#     def withdrew(self,money):
#         self.money=money
#         print(f"Withdrew Rs {self.money}" )
#         if self.__balance >0 and self.money <self.__balance :
#             self.__balance -=self.money
#         else:
#             print("Insufficient Balance")        
#     def get_balance(self):
#         print(f"Final balance= {self.__balance}")
# BA1=BankAccount("Alice",1000)
# BA1.deposite(500)
# BA1.withdrew(1700)
# BA1.get_balance()
# BA1.self.__balance()

#3.
# class Bird:
#     def sound(self):
#         print("Bird makes a sound")
# class Parrot(Bird):
#     def sound(self):
#         print("Parrot says 'Hello'")
# class Sparrow(Bird):
#     def sound(self):
#         print('Sparrow chirps')
# def make_sound(bird):
#     try:
#         bird.sound()
#     except AttributeError:
#         print("Not make sound")
# parrot=Parrot()
# sparrow=Sparrow()
# make_sound(parrot)
# make_sound(sparrow)

#4.
class Book:
    def __init__(self, title, author, copies):
        self.title=title
        self.author=author
        self.copies=copies
    def display_info(self):
        print(f"{self.title},{self.author},{self.copies}")
Books=[]
for book in Books:
    Title=input("Enter book title: ")
    Author=input("Enter Author: ")
    Copies=input("Enter copies: ")
    print("...more books")
    book.append(Title,Author,Copies)
lst=[]
for i in lst:
    i.append(Books)
def search(search):
    search=input("Enter book title to search: ")
    if search in lst:
        return result
    else:
        print("Book not available")
result=display_info()    