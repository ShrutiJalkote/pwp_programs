class method_over:
    def add(self,a,b):
        return(a+b)
    def add(self,a,b,c):
        return(a+b+c)
    def add(self,a,b,c,d):
        return(a+b+c+d)
o=method_over()
print("Addition is:",o.add(10,20,30,40))
print("Addition is:",o.add(10,20,30))
print("Addition is:",o.add(10,20))
        
    
