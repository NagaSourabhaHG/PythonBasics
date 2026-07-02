# f=open("demo.txt","rt")
# data=f.read()
# print(data)

# l=f.readline()
# print(l)
# print(type(data))
# f.close()

# f=open("demo.txt","a+")
# f.write("\n I am NagaSourabha I have pursued engineering in computer science")

# f.close()

# r=open("sample.txt","w")
# r.close()

with open("practise.txt","w") as f:
    f.write("Hello Everyone\n We are learning File I/O\n")
    f.write("using Java\n I like Programming in JAVA")
    f.close()
    f=open("practise.txt","r+")
    data=f.read()
    newdata= data.replace("Java","Python")
    print(newdata)
   

    with open("practise.txt","w+") as f:
        f.write(newdata)
        f.close()
        with open("practise.txt","r+") as f:
            data=f.read()
            n=data.replace("JAVA","python")
            print(n)
            f.write(n)
