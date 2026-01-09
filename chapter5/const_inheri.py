class const_inheri:
    def __init__(self):
        print("constructor of base class")
    def __del__(self):
        print("destructor of base class")
class derived(const_inheri):
    def __init__(self):
        print("constructor of derived class")
    def __del__(self):
        print("destructor of derived class")
print("main area starts")
d=derived()

'''
def function1():
    d1=derived()

function1()
'''
print("main area ends")


