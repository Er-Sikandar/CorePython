#Iterator
#An iterator is an object that contains a countable number of values.

mytuple = ("apple", "banana", "cherry")
myit = iter(mytuple)
print(next(myit))

for x in mytuple:
  print(x)


class MyNumbers:
  def __iter__(self):
    self.a = 1
    return self

  def __next__(self):
    x = self.a
    self.a += 1
    return x

myclass = MyNumbers()
myiter = iter(myclass)

print(next(myiter))

#Module
#Consider a module to be the same as a code library.
import mymodule
mymodule.greeting("Jonathan")

a = mymodule.person1["age"]
print(a)


#Create an alias for mymodule called mx.
#Save this code in a file named mymodule.py
#To create a module just save the code you want in a file with the file extension .py
#Save this code in a file named mymodule.py

import mymodule as mx
b = mx.person1["age"]
print(b)

from mymodule import person1
print (person1["age"])

import platform
x = platform.system()
print(x)
xDir = dir(platform)
print(xDir)


