t=(2,8,2,5,1,2)
print("Repeated Values:")
for i in range(0,len(t)):
    for j in range(i+1,len(t)):
        if t[i]==t[j]:
            print(t[i],end=" ")
print("\nThe value is repeated",t.count(t[i]),"times")
