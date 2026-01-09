#searching for an element in a list

group1=[1,2,3,4,5]
search=int(input("Enter element to search: "))
for element in group1:
    if search==element:
        print("element found in the group1")
        break
else:
    print("element not found in group1")
