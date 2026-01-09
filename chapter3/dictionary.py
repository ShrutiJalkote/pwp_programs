thisdict ={"brand":"Ford","model":"Mustang","year":1964}
print(thisdict) #{'brand': 'Ford', 'model': 'Mustang', 'year': 1964}

print(thisdict["model"])#Mustang

print(thisdict["Model"]) #will give an error

#print all the keys
for x in thisdict:
    print(x)

    
#print all the values
for x in thisdict:
    print(thisdict[x])

#print all the values
for x in thisdict.values():
    print(x)

#print keys and values
for x,y in thisdict.items():
    print(x,y)

    
#add new pair in the dictionary
thisdict["color"]="Red"
print(thisdict) #{'brand': 'Ford', 'model': 'Mustang', 'year': 1964, 'color': 'Red'}

#remove the pair having key model
thisdict.pop("model") #'Mustang'
print(thisdict) #{'brand': 'Ford', 'year': 1964, 'color': 'Red'}

#remove the last inserted pair
thisdict.popitem() #('color', 'Red')
print(thisdict) #{'brand': 'Ford', 'year': 1964}
