class del_attribute:
    x=5
    y=10
    def show_values(self):
        print("x=",self.x)
        print("y=",self.y)
t1=del_attribute()
t2=del_attribute()
t1.show_values()
t2.show_values()
del del_attribute.x
#print("t1.x",t1.x)
#print("t2.x",t2.x)
    
