class Student:
    def __init__(self,name,marks):
       self.name=name
       self.marks=marks

    def print_average(self):
     sum=0
     for val in self.marks:
        sum+=val
     print(self.name , "average of numbers is :" ,sum/3)
    
s1=Student("Sam",[99,98,97])
s1.print_average()