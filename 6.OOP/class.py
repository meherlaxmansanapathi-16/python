class Student:
    def __init__(self,name,roll):
        self.name=name
        self.roll=roll

    def print_details(self):
        print(f"Name:{self.name},Roll:{self.roll}.")

stu1=Student("Dashmi",11)

stu1.print_details()

class BTechStu(Student):
    def __init__(self,name,roll,branch,year):
        super().__init__(name,roll)
        self.branch=branch
        self.year=year

    def print_details(self):
         super().print_details()
         print(f"Branch:{self.branch},Year:{self.year}.")

stu2=BTechStu("Lucky",44,"CSE",2)

stu2.print_details()