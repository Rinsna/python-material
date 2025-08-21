#DICTIONARY

#BASIC SYNTAX

#CREATING A DICTIONARY
# my_dic={"name" :"nijas","age":23 ,"city":"melattur"}
# print(my_dic)
# print(my_dic["age"])
# print(my_dic["melattur"])  #ERROR


 #OR
# my_dic=dict(name="nijas",age=23 ,city="melattur")
# print(my_dic)

# #ACCESSING WITH BRACKET
# my_dic={"name" :"nijas","age":23 ,"city":"melattur"}
# print(my_dic["name"])

# #USING GET METHOD
# print(my_dic.get("name"))
# print(my_dic.get("age"))

#CHANGING DIC ITEM
# my_dic={"name" :"nijas","age":23 ,"city":"melattur"}
# my_dic["age"]=24
# my_dic["name"]="DON"
# my_dic["country"]="INDIA"
# my_dic["animal"]="RINZ"
# my_dic["CAR"]="PORSCHE"
# print(my_dic)

# #REMOVING ITEMS FROM DIC
# #POP KEY
# my_dic={"name" :"nijas","age":23 ,"city":"melattur"}
# age=my_dic.pop("age")
# print(age)
# print(my_dic)

#POPITEM
# my_dic={"name" :"nijas","age":23 ,"city":"melattur"}
# my_dic.popitem()
# print(my_dic)

#DEL STATEMENT
# my_dic={"name" :"nijas","age":23 ,"city":"melattur"}
# del my_dic["name"]
# print(my_dic)

#CLEAR
# my_dic={"name" :"nijas","age":23 ,"city":"melattur"}
# my_dic.clear()
# print(my_dic)



#COPYING A DICTIONARY
#USING COPY
# orginal={"name":"nijas","age":23}
# copied=orginal.copy()
# print(copied)

# #USING DICT
# orginal={"name":"nijas","age":23}
# copied=dict(orginal)
# print(copied)


#NESTED DICTIONARY
# nested = {
#     "person1":{"name":"nijas","age":23},
#     "person2":{"name":"rinz","age":23}
# }
# print(nested["person1"]["name"])

#METHODS
#KEYS /#VALUES /#ITEMS
# my_dic={"name" :"nijas","age":23 ,"city":"melattur"}
# print(my_dic.keys())
# print(my_dic.values())
# print(my_dic.items())

#UPDATE
# my_dic={"name" :"nijas","age":23 ,"city":"melattur"}
# my_dic.update({"age":24,"country":"india"})
# print(my_dic)
