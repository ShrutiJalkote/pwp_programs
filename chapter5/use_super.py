class use_super:
    def sayHello(self):
        print("hello from base class")
class B(use_super):
    def sayHello(self):
        super(B,self).sayHello()
        print("hello from derived class")

b1=B()
b1.sayHello()
    
