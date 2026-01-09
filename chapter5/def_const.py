class def_const:
    def __init__(self): #default cobstructor
        self.age=18
        self.gender="Male"
        self.dept="CS"
    def update_values(self,a,g,d):
        self.age=a
        self.gender=g
        self.dept=d
    def show_values(self):
        print("age",self.age)
        print("gender",self.gender)
        print("department",self.dept)
s1=def_const()
s2=def_const()
print("default values of first student")
s1.show_values()
print("default values of second student")
s2.show_values()
s1.update_values(19,"Male","IT")
print("updated values of first student")
s1.show_values()
    
