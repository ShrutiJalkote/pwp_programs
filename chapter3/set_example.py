fruits = {"apple", "banana", "cherry"}
print(fruits)

#add() method
fruits.add("orange")
print(fruits)


#copy()
x = fruits.copy()
print(x)


#difference()
y = {"google", "microsoft", "apple"}
z = fruits.difference(y)
print(z)


#difference_update()
fruits.difference_update(y)
print(fruits)


#discard()
fruits.discard("banana")
print(fruits)

#intersection()
x = {"apple", "banana", "cherry"}
y = {"google", "microsoft", "apple"}
z = x.intersection(y)
print(z)


#intersection_update()
x = {"apple", "banana", "cherry"}
y = {"google", "microsoft", "apple"}
y.intersection_update(x)
print(y)


#isdisjoint()
x = {"apple", "banana", "cherry"}
y = {"google", "microsoft", "facebook"}
z = x.isdisjoint(y)
print(z)


#issubset()
x = {"a", "b", "c"}
y = {"f", "e", "d", "c", "b", "a"}
z = x.issubset(y)
print(z)


#issuperset()
x = {"f", "e", "d", "c", "b", "a"}
y = {"a", "b", "c"}
z = x.issuperset(y)
print(z)


#pop()
fruits = {"apple", "banana", "cherry"}
fruits.pop()
print(fruits)


#remove()
fruits = {"apple", "banana", "cherry"}
fruits.remove("banana")
print(fruits)

#symmetric_difference()
x = {"apple", "banana", "cherry"}
y = {"google", "microsoft", "apple"}
z = x.symmetric_difference(y)
print(z)

#symmetric_difference_update
x = {"apple", "banana", "cherry"}
y = {"google", "microsoft", "apple"}
x.symmetric_difference_update(y)
print(x)

#union()
x = {"apple", "banana", "cherry"}
y = {"google", "microsoft", "apple"}
z = x.union(y)
print(z)


#update()
x = {"apple", "banana", "cherry"}
y = {"google", "microsoft", "apple"}
x.update(y)
print(x)

'''
#clear method
fruits.clear()
print(fruits)
'''
