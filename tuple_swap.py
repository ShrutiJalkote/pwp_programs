t1=tuple()
n=int(input("Enter number of value in tuple 1"))
for i in range(n):
    a=int(input("Enter elements:"))
    t1=t1+(a,)
t2=tuple()
m=int(input("Enter number of value in tuple 2"))
for i in range(m):
    b=int(input("Enter elements:"))
    t2=t2+(b,)
print("First tuple:",t1)
print("Second tuple:",t2)
print("After Swapping:")
t1,t2=t2,t1
print(t1)
print(t2)
