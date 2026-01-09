class method_over1:
    def add(self,*var_arg):
        sum=0
        for ele in var_arg:
            sum=sum+ele
        return(sum)
        
o=method_over1()
print("Addition is:",o.add(10,20,30,40))
print("Addition is:",o.add(10,20,30))
print("Addition is:",o.add(10,20))
        
    
