class Multiple:
    a=10
    def method1(self):
        print("a=",self.a)
class B:
    b=20
    def method2(self):
        print("b=",self.b)
class derived(Multiple,B):
    c=30
    def method3(self):
        print("c=",self.c)
d=derived()
d.method1()
d.method2()
d.method3()
print("a:",d.a)
print("b:",d.b)
print("c:",d.c)
