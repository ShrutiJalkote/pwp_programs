#program to understand bytes type array

elements=[10,20,0,40,15]
x=bytes(elements)
#for i in x:
#    print(i)

print(x[1])
x[1]=200
print(x[1])
