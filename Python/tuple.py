#TUPLE
#class
tuple=(2,)
print(type(tuple))

#REASSIGNING
tuple=("hi","am","nijas")
tuple=(1,2,3,4)
print(tuple)
print(tuple[1])

#UPDATING(convert list to tuple)
tuple=("BMW","BENZ","RR")
temp_list=list(tuple)
temp_list[1]="lambo"
tuple=temp_list
print(tuple)


#UNPACKING tuple
tuple1=("BMW","BENZ","RR")
(car1,car2,car3)=tuple1
print(car1)
print(car2)
print(car3)

#ASTERISK
tuple2=(1,2,3,4,5,)
(first,*middle,last)=tuple2
print(first)
print(middle)
print(last)

#JOINING
tuple3=(1,2)
tuple4=(3,4,5)
newtuple=tuple3+tuple4
print(newtuple)

#COUNT and INDEX
tuple5=(1,3,4,5,6,6)
print(tuple5.count(6))
print(tuple5.index(5))

#DELETION
tuple5=(1,3,4,5,6,6)
del tuple5