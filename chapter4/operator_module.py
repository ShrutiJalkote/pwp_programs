# Import operator module  
import operator  
# Take two input numbers from user  
x = int(input("Enter first integer number: "))  
y = int(input("Enter second integer number: "))  
# Adding both input numbers  
addResult = operator.add(x, y)  
# Print result  
print("Addition of input numbers given by you is: ", addResult)  
