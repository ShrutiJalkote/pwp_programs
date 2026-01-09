class student:
    def read_data(self):
        self.name=str(input("Enter Name:"))
        self.rollno=int(input("Enter Roll no:"))
        self.branch=str(input("Enter branch:"))
class derived(student):
    def print_data(self):
        print("Name=",self.name)
        print("Roll no=",self.rollno)
        print("Branch=",self.branch)
s=derived()
s.read_data()
s.print_data()


