# DD=#data science
# print(DD)


# #DOCSTRING
# EE="""MY NAME IS NIJAS


# hjdhcsgcsgchsic


# """
# print(EE)


# #FUNCTIONS:

# #syntax:
# def function_name(parameters):
#     """docstring"""
#     statement(s)
#     print or return


#Example

# def greet(name):#parameter
#     print(f"Helo, {name}")
# greet("Alice")#Arguments
# greet("NIjas")
# greet("Rinsna")
# greet("Sinan")


#Example adding 2 numbers

# def add(a,b):
#     return a + b
# print(add(3,4))
# print(add(5,5))

#Division

# def div(a,b):
#     return a / b
# print(div(3,4))
# print(div(5,5))

#Multiplying

# def mul(a,b):
#     return a * b
# print(mul(3,4))
# print(mul(5,5))

#How to combine arithemetic operations in one function

# def arithmetic(a,b):
#     return a+b,a-b,a/b,a*b
# print(arithmetic(4,8))

#               #OR

# def arithmetic(a,b):
#     return f"by adding {a+b}" f"by sub {a-b}" f"by div {a/b}" f"by mul {a*b}"
# print(arithmetic(4,8))


#DOC String

# def add(a,b):
#     """THIs functions adds two numbers"""

#     return a+b
# print(add.__doc__)
# print(add(3,4))




#LAMDA FUNCTIONS

# divv = filter(lambda x:x%5==0 ,range(1,101))
# print (list(divv))


# 1-100 divisible by 5 and square of itself

# num=[i for i in range(1,101) if i%5==0]
# square=map(lambda x:x**2, num )
# print(list(square))


#OR


# square=map(lambda x:x**2,filter(lambda x:x%5==0,range(1,101)))
# print(list(square))



# square=map(lambda x:x**3,filter(lambda x:x%5==0,filter(lambda x:x%3==0,range(1,101))))
# print(list(square))


# maximum of a,b,c

# max=lambda a,b,c:a if a>b and a>c else (b if b>c else c)
# print(max(20,10,15))


# sorting

# pairs =[(1,5),(2,1),(3,9),(5,2)]
# sortedpair=sorted(pairs,key=lambda x:x[1])
# print(sortedpair)





# HIGHER ORDER FUNCTION 

#Example of higher order function
# def increment(n):
#     return lambda x:x+n
# add_5 =increment(5)
# print(add_5(10))




# Arbitary arguments

#SYNTAX
# def function(*args):
    #function body

# values are given in tuple

# Example (sum of numbers)

# def sumnumbers(*args):
#     total=0
#     for i in args:
#         total+=i
#     return total
# result=sumnumbers(1,2,3,4,5,6)
# print(result)


#KEY VALUE ARGU<ENTS(**Kwargs)

#def function(**kwargs)
    #function body

# values are given in dictionary

# def print_details(**kwargs):
#     for key,value in kwargs.items():
#         print(f"{key}: {value}")
# print_details(name="nijas",age=23,city="pmna")



#USING *args and **kwags together

def print_info(*args , **kwargs):
    print("positional arguments= ",args)
    print("keyword arguments= ",kwargs)
print_info(1,2,3,6,7,name="nijas",age=23,city="pmna")
