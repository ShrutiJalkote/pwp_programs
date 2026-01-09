def up_low(x):
    lower=0
    upper=0
    for char in string:  
        if (string.islower()):
            lower=lower+1
        elif (string.isupper()):
            upper=upper+1
    print('the no of lower case:',lower)
    print('the no of upper case',upper)
string='I am Shruti'        
case_counter(string)
