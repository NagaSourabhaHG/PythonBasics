class Student:
    #name="Sourabha"
        
    def __init__(self,fullname,age):
        print(self)
        self.name=fullname
        self.age=age
        print("We are adding the new student")

s1=Student("Thavin",3)
print(s1.name)

s2=Student("Sharvil",3)