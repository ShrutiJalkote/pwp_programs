class destruct:
    def __init__(self):
        print("this is constructor")
    def __del__(self):
        print("this is destructor")


def function1():
    s1=destruct()
def function2():
    s2=destruct()

print("calling function1:")
function1()
print("calling function2:")
function2()
