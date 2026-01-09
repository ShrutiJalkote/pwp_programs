class A:
    attr_1=10
    def method1(self):
        print("hello from method1 of class multilevel")
class B(A):
    attr_2=20
    def method2(self):
        print("hello from method2 of class B")        
class derived(B):
    attr_3=30
    def method3(self):
        print("hello from method3 of class derived")
        
d=derived()
d.method1()
d.method2()
d.method3()
print("value of attr1",d.attr_1)
print("value of attr2",d.attr_2)
print("value of attr2",d.attr_3)
    
