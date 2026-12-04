#Python has several functions for creating, reading, updating, and deleting files.

file = open("filehandling.txt")
#file = open("/home/sikandar/ProjectKeys/DemoApp/Python/filehandling.txt")
print(file.read())

#You can also use the with statement when opening a file:
with open("filehandling.txt") as f:
  print(f.read())
  print(f.read(5)) #Return the 5 first characters of the file.

#Loop through the file line by line:
  for x in f:
    print(x)


with open("filehandling.txt", "a") as wrt:
  wrt.write("\nNow the file has more content!")
  print(file.read())

  #You can return one line by using the readline() method.
print(file.readline())
file.close()


import os
if os.path.exists("filehandling.txt"):
  # os.remove("filehandling.txt")
  print("The file exist & deleted ")
else:
  print("The file does not exist")


#Remove the folder "myfolder":
os.rmdir("filefolder") 