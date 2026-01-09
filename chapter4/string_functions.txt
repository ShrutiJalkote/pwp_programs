#capitalize()  
#Make the the first letter capital of the sentence and remaining all small
string = "python is AWesome."
print('Capitalized String:', string.capitalize())


#casefold
# convert the case into small case
string = "pYthon"
print('lower String:', string.casefold())


#center
#	Returns a centered string
string = "Python" 
print(string.center(12, '*'))

txt = "banana"
x = txt.center(20)
print(x)

#count
#Returns the number of times a specified value occurs in a string
string = "Python is awesome, isn't it?"
substring = "i"
count = string.count(substring)
print("The count is:", count)


#string.count(value, start, end)
#value	Required. A String. The string to value to search for
#start	Optional. An Integer. The position to start the search. Default is 0
#end	Optional. An Integer. The position to end the search. Default is the end of the string
# count after first 'i' and before the last 'i'
count = string.count("i", 8, 25)
print("The count of i is:", count)



#endswith
#Returns true if the string ends with the specified value
text = "Python is easy to learn."

result = text.endswith('to learn') #false
print(result)

result = text.endswith('to learn.') #true
print(result)


#string.endswith(value, start, end)
#value	Required. The value to check if the string ends with
# start	Optional. An Integer specifying at which position to start the search
# end	Optional. An Integer specifying at which position to end the search
result = text.endswith('learn.', 7) #true
print(result)


result = text.endswith('is', 7, 26) #false
print(result)

result = text.endswith('easy', 7, 26) #false
print(result)



#find()
#Searches the string for a specified value and returns the position of where it was found
#        01234567891011   
quote = 'Let it be, let it be, let it be'

result = quote.find('let it')
print("Substring 'let it':", result)


# find returns -1 if substring not found
result = quote.find('small')
print("Substring 'small ':", result)

# How to use find()
if (quote.find('be,') != -1):
    print("Contains substring 'be,'")
else:
    print("Doesn't contain substring")


# default arguments
print("Hello {}, your balance is {}.".format("Adam", 230.2346))

# positional arguments
print("Hello {1}, your balance is {0}.".format("Adam", 230.2346))

# keyword arguments
print("Hello {name}, your balance is {blc}.".format(blc=230.2346,name="Adam"))

# mixed arguments
print("Hello {0}, your balance is {blc}.".format("Adam", blc=230.2346))


# integer arguments
print("The number is:{:d}".format(123))

# float arguments
print("The float number is:{:f}".format(123))


# octal, binary and hexadecimal format
print("bin: {0:b}, oct: {0:o}, hex: {0:x}".format(12))

# integer numbers with minimum width
print("{:5d}".format(12))#   12

# width doesn't work for numbers longer than padding
print("{:2d}".format(1234))

# padding for float numbers
print("{:8.3f}".format(12.2346))   #  12.235

# integer numbers with minimum width filled with zeros
print("{:05d}".format(12))#00012

# padding for float numbers filled with zeros
print("{:08.3f}".format(12.2346))#0012.235

#Searches the string for a specified value and returns the position 0of where it was found
#The index() method finds the first occurrence of the specified value.
#The index() method raises an exception if the value is not found.
sentence = 'Python programming is fun.'

result = sentence.index('is fun')
print("Substring 'is fun':", result)

#result = sentence.index('Java')
#print("Substring 'Java':", result)


#isalnum() Returns True if all characters in the string are alphanumeric
name = "M  234onica"
print(name.isalnum())


#isalpha()	Returns True if all characters in the string are in the alphabet
name = "M1onica"
print(name.isalpha())


#isdecimal()	Returns True if all characters in the string are decimals
s = "28212"
print(s.isdecimal())

#isdigit()	Returns True if all characters in the string are digits
s = "282121"
print(s.isdigit())


#isidentifier()	Returns True if the string is an identifier
str = '@Python22'
print(str.isidentifier())


#islower()	Returns True if all characters in the string are lower case
#isupper()	Returns True if all characters in the string are upper case
s = 'th!s is a1so g00d'
print(s.islower())

#isprintable()	Returns True if all characters in the string are printable
s = 'Space is a printable'
print(s)

print(s.isprintable())


s = '\nNew Line is printable'
print(s)
print(s.isprintable())


s = ''
print('\nEmpty string printable?', s.isprintable())

#isspace()	Returns True if all characters in the string are whitespaces
s = '   \t'
print(s.isspace())

s = ' a '
print(s.isspace())

s = ''
print(s.isspace())

#istitle()	Returns True if the string follows the rules of a title
print("title")
s = 'Python Is Good.'
print(s.istitle())


s = 'Python is good'
print(s.istitle())


s = 'This Is @ Symbol.'
print(s.istitle())

s = '99 Is A Number'
print(s.istitle())

s = 'PYTHON'
print(s.istitle())

#join()	Converts the elements of an iterable into a string
# .join() with lists
numList = ['1','2','3','4']
s=" "

print(s.join(numList))   

#partition()	Returns a tuple where the string is parted into three parts
#Search for the word "bananas", and return a tuple with three elements:
#1 - everything before the "match"
#2 - the "match"
#3 - everything after the "match"
txt = "I could eat bananas all day"
x = txt.partition("mango")
print(x)


txt = "I could eat bananas all banana day" #'I could eat bananas all'   'banana'     'day'

x = txt.rpartition("Banana")

print(x)


#split()	Splits the string at the specified separator, and returns a list
grocery = 'Milk Biscuit1Bread'
print(grocery.split(' '))

#zfill()	Fills the string with a specified number of 0 values at the beginning
a = "hello"
print(a.zfill(10))


#strip()	Returns a trimmed version of the string
s1="  Manjusha  "
print(s1.strip())

'''
ljust()	Returns a left justified version of the string
lower()	Converts a string into lower case
lstrip()	Returns a left trim version of the string
replace()	Returns a string where a specified value is replaced with a specified value
rjust()	Returns a right justified version of the string
rstrip()	Returns a right trim version of the string
startswith()	Returns true if the string starts with the specified value
swapcase()	Swaps cases, lower case becomes upper case and vice versa
title()	Converts the first character of each word to upper case
upper()	Converts a string into upper case
'''

