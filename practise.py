class Student:
    def __init__(self,name,age,grade):
        self.name=name
        self.age=age
        self.__grade=grade

    def getGrade(self):
        print(self.__grade)

s1=Student("Sourabha",18,"A")
s1.getGrade()
#print(s1.__grade)
