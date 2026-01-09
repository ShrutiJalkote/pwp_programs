def my_fun(name, letter):
    file = open(name,"r")
    text = file.read()
    return text.count(letter)
print(my_fun("s1.txt", "S"))
