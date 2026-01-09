#using pass to do nothing
x=0
while x<10:
    x=x+1
    if x>5:
        pass
    print("x=",x)
print("out of loop")
