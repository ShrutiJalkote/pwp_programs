class student_attribute:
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
