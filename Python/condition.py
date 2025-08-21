#CONDITION STATEMENT(if,else,elif)

# IF STATEMENT
# if condition:   
#   execute the statement


# EXAMPLE
# x=10
# if x>5:
#     print("x is greater than 5")

# IF
# x=9
# if x>8:
#     print("x is greater than 8")

# IF ELSE
# x=9
# if x<8:
#     print("x is less than than 8")
# else:
#     print("x is greater than 8")

# x=19           #value is fixed
# if x>19:
#     print("x is greater than 19")
# else:
#     print("x is than or equal to 19")


# x=int(input("enter a number: "))      #it is an input mode where user can enter the vlue in INT mode
# if x>19:
#     print("x is greater than 19")
# else:
#     print("x is than or equal to 19")


#VOTIMG PROBLEM

# age=int(input("enter the age: "))
# if age>=18:
#     print("he/she can vote")
# else:
#     print("he/she can't vote")


# IF ELSE
# percentage =(50/100)*100=====>  converted to percentage 


# per =(total attendend /total attantance)*100

# att1=int(input('enter a total conducting class'))#200
# att2=int(input('enter a total class attended'))#140
# pers=(att2/att1)*100
# if pers>=75:
#     print('he/she can write exam')
# else:
#     print('he /she could not write exam')

#user number  ====> even/odd

# num1=int(input('enter a number: '))
# if num1%2==0:
#     print('num1 is Even')
# else:
#     print('num1 is odd')

#2 number ====>greatest,lowest

# num1=int(input('enter a number: '))
# num2=int(input('enter a number: '))
# if num1>num2:
#     print(f"{num1} is greater")
# else:
#     print(f"{num2} is greater")


# num=10
# print('num is positive')
# print(f"{num} is positive") #f-string
# #or
# print(num,'is positive')


# number is positive or negative
# num=int(input('enter a number: '))
# if num<0:
#     print(f"{num} number is negative")
# elif num>0:
#     print(f"{num} number is positive")
# else:
#     print(f"{num} is zero")







#balance
#which is largest number (3)

# num1=int(input("enter the number"))
# num2=int(input("enter the number"))
# num3=int(input("enter the number"))
# if num1>num2 & num1>num3:
#     print(f"{num1} is largest")
# elif num2>num1 & num2>num3:
#     print(f"{num2} is largest")
# else:
#     print(f"{num3} is largest")

#salary bonus problem

# salary=int(input("enter the salary"))
# year=int(input("enter your year"))
# if year >=5:
#     bonus=(salary*5)/100
#     print(f"your bonus is {bonus} and your salary is now {salary+bonus}")
# else:
#     print(f"you are not eligible for bonus and your salary is now {salary}")


#road tax calculation
#price 100000> 15%tax
    #  50k>10%
    #  50k<5%


# price=int(input("enter the price"))
# if price>=100000:
#     tax=(price*15)/100
# elif 50000<=price<100000:
#     tax=(price*10)/100
# elif price<50000:
#     tax=(price*5)/100
# print('ur tax amount is',tax)



#find second largest 3 numbers

# num1=int(input('enter a number: '))
# num2=int(input('enter a number: '))
# num3=int(input('enter a number: '))
# if (num1>num2) & (num1>num3):#num1 is large
#     if num2>num3:
#         print(f"{num2} is second largest number")
#     else:
#         print(f"{num3} is second largest number")
# elif (num2>num1) & (num2>num3):#num2 is large
#     if num1>num3:
#         print(f"{num1} is second largest number")
#     else:
#         print(f"{num3} is second largest number")
# elif (num3>num1) & (num3>num2):#num3 is large
#     if num1>num2:
#         print(f"{num1} is second largest number")
#     else:
#         print(f"{num2} is second largest number")



#Electricity
# unit=int(input("enter ur units: "))
# if unit<=100:
#     charge=0
#     price=(charge*unit)
# elif 101>=unit<=200:
#     charge=5
#     price=(unit-100)*charge
# else:
#     charge=10
#     price=((unit-200)*charge)+500
# print('your electricity bill is ',price)