'''            LIST DATATYPE
--> list is a collection of different datatype that are enclosed in[] seperated by ,
-->list is mutable
                                                  mutable                                          imutable
                                                  ----------                                       ------------
                                                  datatype can be modified                         cant be modified     
    METHOD                                                                                         so = "python is a language " 
---------------------                                                                              print(so.replace('python','java'))
                                                                                                   print(so)


--->append()
this is used to add different items into list but it will add in the last index position

eg*
any_ = [1,2,3,4]
any-.append(s)
print(any_)
any_.append(10)
print(any_)

--->extend()
this also add a item in the last index position,but it will give each value in the each index position
it will take only iterables(str,list,tuples)

eg*
any_ = [1,2,3,4]
any_.extend('python')
print(any_)
print(len(any_))

--->pop()
this gives the index position of the value
syntax ---> variable_name.pop(index position)

eg*
any_ = [1,2,45,78,23,90]
any_.pop(1)
print(any_)

--->remove()
used to delete the item from the list, but it will delete direct value from list
syntax ---> variable_name.remove(value)

eg*
any_ = [1,2,45,78,23,90]
any_.remove(1)
print(any_)


insert()

so = "python is a language "
print(so.replace('python','java'))
print(so)

all type= [1,'python',(1,2)]
for j in all_type:
print(j)

indexing
any_ = [1,2,'python is a language',[45,78,"Java is a language",[1,23],90],'Hello']
print(any_)

                                            TUPLE
tuple is a collection of diff datatypes reperesented in parentheses () and seperated by ,
it is imutable

METHOD

index()
count()

example of count()

how = (1,2,3,4,"python",[4,5],(90,78))
print(how.count('python")) 
                                            











assignment 
count()
index()
insert()

indexing = [56,[1,2],['python','java'['python is a laungage',153,90],[78,96],'I know C']]
find Know and 153  by using indexing 
