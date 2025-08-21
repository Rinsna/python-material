# #FILE HANDLING

# open:open()
# read:read() readline() readlines
# write:write() writelines()
# close:close()

#READ

# file_path="texting.txt"
# file=open(file_path,'r')
# places=file.read()
# print(places)

# file.close()

#READLINES
# file_path="texting.txt"
# file=open(file_path,'r')
# places=file.readlines()
# for place in places:
#     print(place.strip())

# file.close()

#How to creaate a simple file using write operation

# text=input('Enter a text: ')
# file=open('my_file.txt','w') #write operation
# file.write(text)
# file.close()


#How to make a copy of exact files

# file_path="texting.txt"

# source_data=open(file_path,'r')
# copy_data=open('copy_data.txt','w')

# content=source_data.read()                       #ddddd
# copy_data.write(content)

# source_data.close()
# copy_data.close()


#With operation

# file_path="texting.txt"
# with  open(file_path,'r') as myfile:
#     places=myfile.readlines()
#     for place in places:
#         print(place.strip())


#Append operation
# file_path="texting.txt"

# nation=input('Enter a new nation: ')
# capital=input('Enter a corrspnding ')
# # file=open(file_path,'a')
# # file.write("\n"+nation+'-'+capital)
# # file.close()
#            #or

# with open(file_path,'a') as file:
#     file.write("\n"+nation+'-'+capital)


#file with readline

# file_path="texting.txt"
# with open(file_path,'r') as file:
#     places=file.readline()
#     places1=file.readline()
#     print(places)
#     print(places1)


#Malayalam text reading
# file_path="copy_data_mala.txt"
# with open (file_path,'r',encoding='utf-8') as file:
#     places=file.read()
#     print(places)

#Malayalam text reading
# try:
#     file_path="copy_data_mala.txt"
#     with open (file_path,'r',encoding='utf-8') as file:
#         places=file.read()
#         print(places)
# except Exception:
#     print("to change the encoding method to utf-8")
    

#utf-8 ==> all languages/characters are included in this encoding method
#cp1252 ==> Here system automatically goes to encoding method, if the data is not here we can change the encoding method to another like utf-8



#Hindi text reading
# file_path="copy_data_hin.txt"
# with open (file_path,'r',encoding='utf-8') as file:
#     places=file.read()
#     print(places)


#Using 'r+' methods

# with open("copy_data.txt", "r+") as file:
#     lines = file.readlines()
#     lines[0] ="swedish - stockholm\n"
#     file.seek(0)
#     file.writelines(lines)

#Using "w+" methods

# with open ("my_file.txt", "w+") as file:
#     file.write("temporary - data\n")
#     file.seek(0)
#     print(file.read())


#Exception Handling

# try:
#     num=int(input("Enter a number: "))
#     result = 10 / num
# except ZeroDivisionError:
#     print("Division by zero is not allowed")
# else:
#     print(f"The result is {result}")
# finally:
#     print("This will always be printed")

#hello python