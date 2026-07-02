student={"name":"Sourabha",
         "age":29,
         "gender":"Female",
         "JobRole":"SeniorSoftwareTestEngineer",
         "Place":"Bangalore",
         "marks":{"JAVA":89,
         
                  "Python":87,
                  "English":78}
         }

print(student["age"])
print(student["gender"])
print(student["marks"]["JAVA"])
#print(student.marks.keys())
print(student.items())
print(student.keys())
print(student.values())
