n = int(input("Enter the value:"))
first=0
second=1
print(first," ",end="")
print(second," ",end="")
next_number=second
count=1

while(count<=n):
     print(next_number," ",end=" ")
     count=count+1
     first=second
     second=next_number
     next_number=first+second
     
