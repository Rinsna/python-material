#SLICING (taking one word from string)

s="Hello world"
# print(s[0:5])
# print(s[-5:])
print(s[::-1])
print(s[0:11:2])


# REPLACING METHOD

s="Hello world"
new_s=s.replace("Hello","Python")
print(new_s)


# CONCATINATION

s1="Hello"
s2="world"
Result=s1+" ,"+s2
print(Result)

#JOIN

word=["rinz","is","a","monkey"]
sentence=" ".join(word)
print(sentence)


#FORMAT

name="Nijas"
age=23
string="My name is %s and my age is %d"% (name,age)
print(string)

name="Nijas"
age=23
string="My name is {} and my age is {}".format (name,age)
print(string)


string="My name is {s} and my age is {d}".format (s="Nijas",d=23)
print(string)

name="Nijas"
age=23
string=f"My name is {name} and my age is {age}"
print(string)

# STRING METHODS

s="HELLO WORLD"
print(len(s))
print(s.strip())
print(s.split(','))
print(s.find("W"))
print(s.startswith("H"))
print(s.endswith("d"))
print(s.upper())
print(s.lower())


