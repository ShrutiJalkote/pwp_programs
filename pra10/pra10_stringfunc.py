#capitalize()
str1="Python is AWesome"
print("capitalize() String:",str1.capitalize())

#casefold()
str1="pYthon"
print("casefold() String:",str1.casefold())

#center()
str1="Python"
print("center() String:",str1.center(12,"*"))

#count()
str1="Python is awesome, isn't it?"
substr="is"
print("count() String:",str1.count(substr))
print("count() String using index:",str1.count("i",8,25)) # "i" is character to find, 8 is start index, 25 is end index

#endswith()
str1="Python is easy to learn."
print("endswith() String:",str1.endswith('to learn.'))

#find()
str1="let's go, let's go, let's go"
print("find() String:",str1.find("let's go"))

#format()
print("format():","Hello {}, your balance is {}.".format("Shruti",4067.80))

#index() for serching
str1="Python program is fun"
print("index():",str1.index("is fun"))

#isalnum()
str1="S7ru1i"
print("isalnum():",str1.isalnum())

#isalpha()
str1="Shruti"
print("isalpha():",str1.isalpha())

#isdecimal()
str1="123"
print("isdecimal():",str1.isdecimal())

#isdigit()
str1="157"
print("isdigit():",str1.isdigit())

#isidentifier()
str1="Python27"
print("isidentifier():",str1.isidentifier())

#islower()
str1="to lower case"
print("islower():",str1.islower())

#isupper()
str1="TO UPPER CASE"
print("isupper():",str1.isupper())

#isprintable()
str1="Space is printable"
print("isprintable():",str1.isprintable())

#isspace()
str1=" "
print("isspace():",str1.isspace())

#istitle()
str1="Python Is Good."
print("istitle():",str1.istitle())

#join()
numList=['1','2','3','4','5']
print("join():","@".join(numList))
str1=" "
print("join():",str1.join(numList))

#partition()
str1="I could eat bananas all day"
print("partition():",str1.partition("banana"))

#rpartition()
str1="I could eat bananas all day"
print("rpartition():",str1.rpartition("bananas"))

#split
str1="Shruti@18@Solapur"
print("split():",str1.split("@"))

#zfill()
str1="shruti"
print("zfill():",str1.zfill(10))


#strip()
str1="  Shruti"
print("strip():",str1.strip())










