import array as ar

i=ar.array('i',[1,2,3,4,10])
for j in i:
    print(j)
print(i.buffer_info())#Gives a tuple which holds address of the array first and size of the array 

print(i.reverse())
print(i)

i=ar.array('u',['m','a','n','g','o'])
for e in i:
    print(e)

j=0
while(j<len(i)):
    print(i[j])
    j+=1
print(bin(25))
print(hex(25))
print(oct(25))
