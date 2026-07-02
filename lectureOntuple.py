tup=(12,3,3,4,4,5,2)
print(type(tup))
#tup=(1,)
# print(type(tup))
print(tup.index(3))
print(tup.count(4))
 
movielist=[]
# movielist1=(input("Enter favorite movie"))
# movielist2=(input("Enter favorite movie"))
# movielist3=(input("Enter favorite movie"))

# movieList=[movielist1,movielist2,movielist3]
# print(movieList)

# movielist.append(movielist1)
# movielist.append(movielist2)
# movielist.append(movielist3)
# movielist.insert(2,"Cool")
# print(movielist)

#Check if the list is palindrome
list1=[1,2,1]
copy_list=list1.copy()
copy_list.reverse()
print(copy_list)
if(list1==copy_list):
    print("list is palindrome")
else:
    print("list is not palindrome")

    #Count number of students with grade A in following below tuple 
tup= ("C","D","A","A","B","B","A")

noOfAgrade=tup.count("A")
print(f"No of students with grade A are {noOfAgrade}")



newlist= list(tup)
newlist.sort()
print(newlist)

'''
Tuple and Indexing:** You are given a tuple of fruits: ```python fruits = ("apple", "banana", "cherry", "orange", "grapes", "mango") ``` * Print the fruit at index `2`. * Print the last two fruits using slicing. * Convert the tuple into a list, add one more fruit `"kiwi"`, and convert it back to a tuple.
'''

fruits_tup=("apple","Banana","Cherry","orange","grapes","mango")
print(fruits_tup[2])
print(fruits_tup[-2:])

newlist=list(fruits_tup)
newlist.append("kiwi")
newtuple=tuple(newlist)
print(newtuple)

fruits=["apple","banana","cherry"]
print(fruits[1])
fruits.append("orange")
print(fruits)
cordinates=(10,20)
print(cordinates[0])
# cordinates[0]=90
print(len(fruits))
print(len(cordinates))
numbers=[1,29,22,3,3,3,12,3,1,3]
numbers.remove(3)
print(numbers)
numbers.sort(reverse="True")
print(numbers)

for i in numbers:
    print(i)