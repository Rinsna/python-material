# #SETS

# #CREATING A SET
# set={5,6,8,5}
# print(set)

# #CREATING AN EMPTY SET
# myset={}
# print(myset)

# #ACCESSING ITEMS
# myset={10,20,30,40}
# for items in myset:
#     print(items)


#ADD n UPDATE
# set={1,2,3}
# set.add(4)
# print(set)

# set={1,2,3,4}
# set.update([4,5,6,7])
# print(set)


#REMOVING ITEMS FROM SET

#REMOVE
# set={1,2,3,4,5}
# set.remove(3)
# print(set)

# #DISCARD
# set={1,2,3,4,5}
# set.discard(6)
# print(set)

# #POP
# set={1,2,3,4,5}
# removeditem=set.pop()
# print(removeditem)

# #CLEAR
# set={1,2,3,4,5}
# set.clear()
# print(set)

#JOINIG SETS

#UNION
# set1={1,2,3,4}
# set2={4,5,6,7}
# res=set1.union(set2)
# print(res)

# #INTERSECTION
# set1={1,2,3,4}
# set2={4,5,6,7}
# res=set1.intersection(set2)#&
# print(res)

# #SET DIFFERENCE
# set1={1,2,3,4}
# set2={4,5,6,7}
# res=set1-set2
# print(res)

# #SYMMETRIC DIFFERENCE
# set1={1,2,3,4}
# set2={4,5,6,7}
# res=set1^set2
# print(res)

#COPY
# set={1,2,3}
# myset=set.copy()
# print(myset)

#SUBSET
# set1={1,2}
# set2={1,2,3,4,5}
# print(set1.issubset(set2))
# print(set2.issubset(set1))
# print(set1.issuperset(set2))
# print(set2.issuperset(set1))

#FROZEN SET
# myfrozen=frozenset({1,2,3,4,5})
# print(myfrozen)




    