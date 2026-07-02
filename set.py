names={"Sourabha","Bhuvan","charan"}
print(type(names))
print(names)
names={(1,2,3,4),(1,4,5)}
#Basically elements in the set are immutable but set is mutable
print(names)
print(len(names))
names.clear()
print(names)
print(len(names))
set1={1,2,3,5,6,7,8}
set2={1,2,6,7,8,9,9,9,20,20}
print(set1.union(set2))
print(set1.intersection(set2))
print(set1)
print(set2)

dict={
    

    "table":["a piece of furniture","list of facts and figures"],
    "cat":"a small animal"


}

print(dict["table"][0])
setofsub={"python","java","c++","python","javascript","java","python","java","c++","c"}
print(f"number of classroom needed is ",len(setofsub))

dict={}
mark1=int(input("please enter first subject marks "))

dict.update({"physics":mark1})

mark2=int(input("Please enter marks of second subject"))

dict.update({"Maths":mark2})
mark3=int(input("Please enter marks of second subject"))

dict.update({"English":mark3})

print(dict)

a=9
b="9.0"

setn={a,b}
print(setn)