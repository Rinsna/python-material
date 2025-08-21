#1.print pattern

# n=int(input("enter no of rows"))
# for i in range(1,n+1):
#     space=n-i
#     stars=2*i-1
#     print(" "*space + "*" * stars)
# for i in range(n-1,0,-1):
#     space=n-i
#     stars=2*i-1
#     print(" "* space + "*" * stars)


#2.Armstrong or not

# n=int(input("enter the number: "))
# sum=0
# temp=n
# digit=0
# while n>0:
#     rem=n%10
#     digit=rem**3
#     sum=sum+digit
#     n=n//10
# if sum==temp:
#     print(f"{temp} is armstrong")
# else:
#     print(f"{temp} is not armstrong")


# #3. find missing number

# set1={1,2,4,5,6}
# n=6
# list1=list(set1)
# sum_of_list=0
# for i in list1:
#     sum_of_list +=i
# expected_sum=(n*(n+1)/2)
# missing_number=expected_sum-sum_of_list
# print(missing_number)



def sum_digits(n):
    s=0
    while n>0:
        s+=n %10
        n//=10
    return S
def find_smallest(S,D):
    num=1
    while True:
        if sum_digits(num)==S and num % D==0:
            return num
        num =+1


S=int(input("Enter the desired digit sum (S):")) 
D=int(input("Enter the divisor (D):")) 
result=find_smallest(S,D)
print(f"Smallest number with digit sum {S} and divisible by {D} is : {result}")



# Hollow Butterfly Pattern

# n = 5  # number of rows 

# for i in range(1, n + 1):
#     for j in range(1, i + 1):
#         if j == 1 or j == i:
#             print("*", end=" ")
#         else:
#             print(" ", end=" ")
    
#     for j in range(2 * (n - i)):
#         print(" ", end=" ")
    
#     for j in range(1, i + 1):
#         if j == 1 or j == i:
#             print("*", end=" ")
#         else:
#             print(" ", end=" ")
#     print()

# for i in range(n, 0, -1):
#     for j in range(1, i + 1):
#         if j == 1 or j == i:
#             print("*", end=" ")
#         else:
#             print(" ", end=" ")
    
#     for j in range(2 * (n - i)):
#         print(" ", end=" ")
    
#     for j in range(1, i + 1):
#         if j == 1 or j == i:
#             print("*", end=" ")
#         else:
#             print(" ", end=" ")
#     print()