class Student:

    college_name="AIS"
    def __init__(self,name,age):
        self.name=name
        self.__age=age
        
    def printAge(self):
            print(self.__age)
            self.__hello()
    def __hello(self):
         print("hello",self.name)
            

s1=Student("Ravi",10)
print(s1._Student__age)
# s1.printAge()
# #s1.__hello()
# print(Student.college_name)