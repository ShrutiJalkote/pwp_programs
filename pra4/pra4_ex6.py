a=float(input("Enter Marks in English:")) 
b=float(input("Enter Marks in Maths:")) 
c=float(input("Enter Marks in Physics:")) 
d=float(input("Enter Marks in Chemistry:")) 
e=float(input("Enter Marks in Computer Science:")) 
avg=((a+b+c+d+e)/500)*100 
if(avg>=80): 
	print("You have secured A grade and your percentage is ", avg) 
elif(avg>=60 and avg<80): 
	print("You have secured B grade and your percentage is ", avg ) 
elif (avg>=40 and avg<60): 
	print("You have secured C grade and your percentage is ", avg) 
elif (avg<40): 
	print( "You are fail") 
