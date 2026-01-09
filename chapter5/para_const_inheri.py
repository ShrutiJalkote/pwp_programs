class para_const_inheri:
    name=None
    idNumber=0
    def __init__(self,name,idNumber):
        self.name=name
        self.idNumber=idNumber
class Employee(para_const_inheri):
    def __init__(self,name,idNumber,salary,post):
        para_const_inheri.__init__(self,name,idNumber)
        self.salary=salary
        self.post=post
    def display_details(self):
        print("Name",self.name)
        print("roll_number",self.idNumber)
        print("salary",self.salary)
        print("post",self.post)
e=Employee("A",1,10000,"clerk")
e.display_details()
        
    
