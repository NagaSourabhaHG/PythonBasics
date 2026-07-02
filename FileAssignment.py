# with open("practise.txt","r") as f:
#     data=f.read()
#     if(data.find("learning")!=-1):
#         print("learning available in File ")


# def check_for_line():
#     with open("practise.txt","r")as f:
#      word="pyq"
#      line_no=1
#      data=True
#      while data:
#         data=f.readline()
#         if(word in data):
#            print(line_no)
#            return 
#         line_no+=1
#      else:
#         return-1
# print(check_for_line())

# with open("numbers.txt","w+") as f:
#   f.write("1,2,45,6,8")
#   f.close()
#   with open("numbers.txt","r+") as f:
#    data=f.read()
#   print(data)

#   list=data.split(",")
#   print(list)
#   count=0
#   for i in list:
#     if(int(i)%2==0):
#       count+=1
# print(count)

# with open("text.txt","x+")as f:
#     f.write("Hello")
#     f.close()
with open("text.txt","r+")as f:
        f.write("abcd")
        f.close()
with open("text.txt","r+")as f:
    f.write("bha")
   
    d=f.read()
    print(d)
    f.close()
    with open("text.txt","w+")as f:
          l=f.read()
          print(l)
          f.close()
          with open("text.txt","a+")as f:
            f.write("SourabhaTharun")
            f.close()
            import os
            os.remove("text.txt")