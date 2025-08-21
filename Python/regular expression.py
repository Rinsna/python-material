# types
import re
#search

# text="hello world"
# match=re.search(r"d",text)
# print(match)

#match

# text="hi 444 heloo 5685"
# match=re.match(r"hi",text)
# print(match)

# #findall

# text="hi 444 heloo 5685"
# match=re.findall(r"\d",text)
# print(match)

# text="hi 444 heloo 5685"
# match=re.findall(r"\D+",text)
# print(match)

# #sub

# text="hi 444 heloo 5685"
# match=re.sub(r"\D+","abc",text)
# print(match)

# text="hi 444 heloo 5685"
# match=re.sub(r"\d+","123",text)
# print(match)



# MULTI LINE

# Ignore case

# text="heloo World "
# match=re.search(r"world",text,re.IGNORECASE)
# print(match)

# # Splitting
# text="nijas,rinz;nnn,jjj"
# match=re.split(r"[,;]",text)
# print(match)

#Multiline

# text="""rinz is very ugly fellow
# but very nice women"""
# match=re.search(r"rinz",text,re.MULTILINE)
# print(match)

# Dotall

text="""rinz is very ugly fellow
but very nice women"""
match=re.search(r"w.bu",text,re.DOTALL)
print(match.group())