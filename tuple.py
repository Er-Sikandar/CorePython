#Tuples are used to store multiple items in a single variable.
#A tuple is a collection which is ordered and unchangeable and allow duplicate values.

#NOT a tuple
notuple = ("apple")
print(type(notuple))
#One item tuple, remember the comma.
firstuple = ("apple",)
print(type(firstuple))

#Create an empty tuple.
emptuple = ()
print(type(emptuple))

thistuple = ("apple", "banana", "cherry")
print(thistuple)
print("---------access tuples----------")
print(thistuple[1])
print(thistuple[-1])
print(thistuple[:1])
print(thistuple[1:])
print(thistuple[1:2])
print(thistuple[-3:-1])
print(len(thistuple))
for x in thistuple:
  print("Loop:",x)

if "apple" in thistuple:
  print("Yes, 'apple' is in the fruits tuple")
#Tuples can also be created without the parentheses.
noPerenthisistuple = "apple", "banana", "cherry"
print(noPerenthisistuple)
#A tuple with strings, integers and boolean values.
tuple1 = ("abc", 34, True, 40, "male")
print(tuple1)

#Using the tuple() method to make a tuple.
maketuple = tuple(("apple", "banana", "cherry")) # note the double round-brackets
print(maketuple)

tuplechar = ("a", "b" , "c")
tupleInt = (1, 2, 3)
tupleJoin = tuplechar + tupleInt
print(tupleJoin)

fruits = ("apple", "banana", "cherry")
multituple = fruits * 2
print(multituple)


