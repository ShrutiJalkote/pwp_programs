for i in range(3):
    for j in range(0,3-i-1):
        print(" ",end="")
    for j in range(2*i+1):
        print("*",end="")
    print()

for i in range(3-1,0,-1):
    for j in range(3,i,-1):
        print(" ",end="")
        
    for j in range(2*i-1,0,-1):
        print("*", end="")
    print()
