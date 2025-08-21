#CONTROL FLOW STATEMENTS


#PASS

# x=4
# if x>5:
#     pass
# else:
#     print("hello world")


# #CONTINUE

# for x in range(0,5):
#     if x==3:
#         continue
#         x=+1
#     print(x)

# #BREAK
# for x in range(0,5):
#     if x==3:
#         break
#         x=+1
#     print(x)


#NESTED FOR LOOP

# for i in range(3):
#     for j in range(2):
#         print(f"i={i} , j={j}")




#SUM of n Natural numbers
# n=int(input("Enter a number: "))
# i=0
# sum=0
# while i<=n:
#     sum=sum+i
#     i=i+1
# print(sum)



#CALCULATOR

# num1=int(input("Enter a number: "))
# num2=int(input("Enter a number: "))
# operators=str(input("Enter the operators + or - or / or *"))

# if operators=="+":
#     sum=num1+num2
#     print(sum)
# elif operators=="-":
#     sub=num1-num2
#     print(sub)
# elif operators=="/":
#     print("cannot divisible " if num2==0 else num1/num2)

# # elif operators=="/":
# #     if num2==0:
# #         print("cant divisible")
# #     else:
# #         div=num1/num2
# #         print(div)

# elif operators=="*":
#     mul=num1*num2
#     print(mul)
# else:
#     print("Error")


# #PRINTING A PATTERN
# n=int(input("Enter a number: "))
# for i in range(1,n+1):
#     print(i,end=" ")
#     for j in range(i,n+1):
#         print(" ")

# for i in range(10,31):
# #     print(i)

# for i in range(30,9,-1):
#     print(i)

# for i in range(10,51,5):
#     print(i)

# for i in range(11,51):
#     if i%5==0:
#         print(i)

# sum=0
# num=int(input("enter the numbers: "))
# num2=int(input("enter the numbers: "))
# for i in range(num,num2+1):
#     sum=sum+i
# print(sum)

# num=int(input("enter a number: "))
# for i in range(1,11):
#     print(i,"*",num,"=",i*num)

#sum of ODD n EVEN

# num1=int(input("Enter a number: "))
# num2=int(input("Enter a number: "))
# odd_sum=0
# even_sum=0
# for i in range(num1,num2+1):
#     if i%2==0:
#         even_sum=even_sum+i
#     else:
#         odd_sum=odd_sum+i
# print(f"odd sum ={odd_sum}")
# print(f"even sum={even_sum}")


#to check PRIME or NOT

# n=int(input("enter a number:"))
# flag=0
# for i in range(2,n):
#     if n%i==0:
#         flag=1
# if flag>0:
#     print(n, "is not a prime" )
# else:
#     print(n, "is prime number")

# #FACTORIAL

# n=int(input("Enter a number: "))
# fact=1
# if n==1 or n==0:
#     print("factorial=1")
# else:
#     for i in range(2,n+1):
#         fact=fact*i
#     print(fact)

# str1='s o ft ro n ii cs'
# print(str1)
# for i in str1:
#     if i==" ":
#         continue
#     print(str(i))


# limit=int(input("size of array: "))
# arr=list(input(f"enter the {limit} numbers: "))
# sum=0
# even=[]
# odd=[]
# sum_even=0
# sum_odd=0
# for i in arr:
#     if int(i)%2==0:
#         even.append(i)
#         sum_even=sum_even+int(i)
#         count_even=len(even)
#     else:
#         odd.append(i)
#         sum_odd=sum_odd+int(i)
#         count_odd=len(odd)
#     max_num=max(arr)
#     min_num=min(arr)
#     sum=sum+int(i)
    

# print(max_num)
# print(min_num)
# print(sum)
# print(even)
# print(odd)
# print(sum_even)
# print(sum_odd)
# print(count_even)
# print(count_odd)

