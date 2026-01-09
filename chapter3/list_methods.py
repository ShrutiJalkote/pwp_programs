#python list methods

lst=[10,20,30,40,50]

#append
lst.append(60)
print('list after appending 60:',lst) # 10 20 30 40 50 60

#copy()
lst1=lst.copy()
print('newly created list after copy',lst1) # 10 20 30 40 50 60

#count()
n=lst.count(50)
print('no. of times 50 found in the list',n) # 1

#extend
lst.extend(lst1)
print('lst after appending lst1',lst) # 10 20 30 40 50 60 10 20 30 40 50 60

#index
i=lst.index(50)
print('index of 50 is',i) # 4

#insert
lst.insert(5,55)
print('after inserting',lst)# 10 20 30 40 50 55 60 10 20 30 40 50 60

#pop
lst.pop()
print('list after popping end element',lst) # 10 20 30 40 50 55 60 10 20 30 40 50 

#sort
lst.sort()
print('after sorting',lst) # 10 10 20 20 30 30 40 40 50 50 55 60

#sum
add=sum(lst)
print('sum is',add) # 450

#max
maximum=max(lst)
print('maximum is ',maximum) #60

#min
minimum=min(lst)
print('maximum is ',minimum) #10

#intersection
lst3=[10,20,50,22,35]
set1=set(lst) #10 20 30 40 50 55 60 10 20 30 40 50
set2=set(lst3) #10,20,50,22,35

set3=set1.intersection(set2) # 10 20 50

common=list(set3)
print('common elements are',common)

#len() method
length=len(lst)
print('number of elements in list',length) #12


#clear()
lst.clear()
print('list after removing all the elements',lst)

