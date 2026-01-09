class man_const_destruct:
    def __init__(self):
        print("this is constructor")
    def __del__(self):
        print("this is destructor")

print("declaring object")
t1=man_const_destruct() #constructor?? automatic??
t1.__init__() #manually
t1.__del__()
print("last line")
