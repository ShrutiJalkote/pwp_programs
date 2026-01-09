import sys
n=len(sys.argv)
print("Total Arguments:",n)
print("Name of the python script:",sys.argv[0])
print("Argument passed:",end=" ")
for i in range(1,n):
    print(sys.argv[i],end=" ")
res=0
for i in range(1,n):
    res=res+int(sys.argv[i])
print("Sum=",res)
