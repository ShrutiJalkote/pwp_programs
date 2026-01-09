d1={'a':100,'b':200,'c':300}
d2={'a':300,'b':200,'d':400}
for i,j in d1.items():
    if i in d2:
        d2[i]=d1[i]+d2[i]
    else: 
        d2[i]=j    
print(d2)
