import numpy as np
m1=np.array([1,2,3,4])
m2=np.array([4,3,1,5])
m1.shape=(2,2)
print(m1)
m2.shape=(2,2)
print(m2)
op=input("Enter operation (+ for addition, - for subtraction, * for multiplication, / for division): ")
if op=='+':
    res=m1+m2
elif op=='-':
    res=m1+m2
elif op== '*':
    res=m1*m2
elif ope=='/':
    res= m1/m2
else:
    print("Invalid operation")

print("Result:")
print(res)

