#Loop
#while loop works ,if the condtion is true

# a=10
# while a<=10:
#     print('Hello')
# else:
#     print('hii')


#Multiplication using 5

# a=5
# while a<=50:
#     print(a)
#     a+=5


# revering order

# a=50
# while a>=5:
#     print(a)
#     a-=5




#Print Even numbers between 10 n 253

# a=10
# while a<=253:
#     print(a)
#     a+=2


#print odd numbers between 10 n 253

# a=10
# while a<=253:
#     if a%2!=0:
#         print(a)
#     a+=1


#9-999 divided by 3 and 5

# a=9
# while a<=999:
#     if a%3==0 and a%5==0:
#         print(a)
#     a+=1


#For loop

#SYNTAX
# for i in range()
#    print()

# 1-30 printing :

# for i in range(0,31,2):
#     print(i)

# 3-67 odd numbers printing
# for i in range(3,68,2):
#     print(i)

# 4-107 odd numbers printing
# for i in range(4,108):                            ddddd
#     if i%=2!=0:
#         print(i)


#Using list
# lst=[1,2,3,4,5,6,6,8,4,3,5,6,7,8,4]
# lst1=[]
# for i in lst:
#     if i%2==0:
#         lst1.append(i)
# print(lst1)


#Sum between the given 2 numbers

# num1=int(input("enter the number"))
# num2=int(input("enter the number"))
# for



#PATTERNS
#To print pattern like this
#1 1 1
#2 2 2
#3 3 3
# for i in range(1,4):#row
#     for j in range(1,4):#column
#         print(i,end=' ')
#     print()#new line


#To print like this 
# 12345
# 12345
# 12345
# 12345
# 12345
# 12345
# 12345
# for i in range(1,8):
#     for j in range(1,6):
#         print(j,end=' ')
#     print()



#To print like this 
# 1 
# 2 2 
# 3 3 3
# 4 4 4 4
# 5 5 5 5 5

# for i in range(1,6):
#     for j in range(1, i+1):
#         print(i, end=" ")
#     print()# 

#To print like this 

# 1 1 1 1 1 
# 2 2 2 2 
# 3 3 3
# 4 4
# 5

# for i in range(1,6):
#     for j in range(6-i):
#         print(i, end=" ")
#     print()


#To print like this 

# 5 5 5 5 5 
# 4 4 4 4 
# 3 3 3
# 2 2
# 1

# for i in range(5,0,-1):
#     for j in range(i):
#         print(i, end=" ")
#     print()

#To print like this 

# 0 
# 0 0 
# 0 0 0
# 0 0 0 0
# 0 0 0 0 0

# for i in range(1,6):
#     for j in range(i):
#         print(0, end=" ")
#     print()

#To print like this 

# 1 
# 2 1 
# 3 2 1
# 4 3 2 1
# 5 4 3 2 1

# for i in range(1,6):
#     for j in range(i,0,-1):
#         print(j, end=" ")
#     print()

#To print like this 

# 0 1 2 3 4 5 
# 0 1 2 3 4 
# 0 1 2 3
# 0 1 2
# 0 1

# for i in range(6,1,-1):
#     for j in range(i):
#         print(j, end=" ")
#     print()

#To print like this

# 0 
# 0 1 
# 0 2 4
# 0 3 6 9
# 0 4 8 12 16
# 0 5 10 15 20 25

# for i in range(0,6):
#     for j in range(i+1):
#         print(i*j, end=" ")
#     print()


#Half pyramid

# * 
# * * 
# * * *
# * * * *
# * * * * *
# * * * * * *
# * * * * *
# * * * *
# * * *
# * *
# *

# for i in range(1,6):
#     for j in range(i):
#         print('*', end=" ")
#     print()

# for i in range(6,0,-1):
#     for j in range(i):
#         print('*', end=" ")
#     print()


#Divisible by 3 and 5 between 1 - 100
# list the value


# lst=[]
# for i in range(1,101)
# if i%3==0 and i%5==0:
#     lst.append(i)
# print(lst)

# OR
# In List compreshension
# syntax:
# lst=[output range condition and]
# lst=[output if output else if range]

# lst=[i for i in range(1,101) if i%3==0 and i%5==0]
# print(lst)



# list between 30 and 50 which is even or odd

# lst=[]
# for i in range(30,51):
#     if i%2==0:
#         lst.append(f"{i} is even")
#     else:
#         lst.append(f"{i} is odd")
# print(lst)

# #to lst comprehension
# lst=[f"{i} is even" if i%2==0 else f"{i} is odd" for i in range(30,51)]
# print(lst)

