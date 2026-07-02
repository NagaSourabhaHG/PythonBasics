i=1
while i<=5:
    print("Sourabha",i)
    i+=1
    
    
print(i)

#Print the numbers from 1 to 100 
i=1
while i<100:
    print(i)
    i+=1

    print(i)

i=100
while i>=1:
        print(i)
        i-=1


#Print the multiplication of the table n 

n=int(input("Please input the value of n "))
i=1
while i<=10:
    print( n*i)
    i+=1





list_nums=[1,4,9,16,25,36,49,64,81,100]
heroes=["ironman","spiderman","sharvil",1,2,3,"ganesh"]
index=0
while index<len(list_nums):
     print(list_nums[index])
     index+=1       

num=int(input("please enter the number "))
num_tuple=(1,4,9,16,25,36,49,64,81,100,101)
i=0
while i<len(num_tuple):
    if(num==num_tuple[i]):
         print("Element found",i)
         print("End of the loop")
         break
    else:
         print("Finding")
    i+=1


i=1
while(i<10):
         if(i%2!=0):
              i+=1
              continue #Acts as skip
         else:
              print(i)
              i+=1



     
    
Str="Hello Sourabha"
for i in Str:
     print(i)
else:
     print("Loop ended")

     list_nums=[1,4,9,16,25,36,49,64,81,100]
     for i in list_nums:
          print(i)

tuple_nums=(1,4,9,16,25,36,49,64,81,100)
index=0
for i in tuple_nums:
 if(i==3):
    print("Element found in iteration ",index)
    index+=1
    break
 else:
    print("Finding")
    index+=1
#start stop step
    for i in range(2,100,2):
         print(i)

         for i in range(1,100):
              print(i)
              
         for i in range(100,1):
              print(i)