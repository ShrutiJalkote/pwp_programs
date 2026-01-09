class student:
    roll=0
    name=""
    wt=0.0
    def accept_details(self):
        print("enter roll number")
        self.roll=int(input())
        print("enter name")
        self.name=str(input())
        print("enter weight")
        self.wt=float(input())
    def show_details(self):
        print("Roll number",self.roll)
        print("name:",self.name)
        print("weight",self.wt)
s1=student()
s2=student()
print("Accepting details of the first student")
s1.accept_details()
print("Accepting details of the second student")
s2.accept_details()
print("showing the details of first student")
s1.show_details()
print("showing the details of second student")
s2.show_details()
        
        
                   
