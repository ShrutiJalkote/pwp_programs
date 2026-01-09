x=input("Enter the string:- ")
def count(x):
  u=0
  l=0
  for i in x:
      if i>='a' and i<='z':
       l=l+1

      if i >='A' and i<='Z':
       u=u+1

  print("Lower Case letter in the String",l)
  print("Upper Case letter in the String",u)
count(x)
