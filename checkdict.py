#Dictionaries are used to store data values in key:value pairs.

thisdict = {
  "brand": "Ford",
  "electric": False,
  "year": 1964,
  "colors": ["red", "white", "blue"]
}
print(thisdict)
if "electric" in thisdict:
  print("Yes, 'model' is one of the keys in the thisdict dictionary")
print(len(thisdict))
print(thisdict["brand"])
k = thisdict.keys()
print(k) #before the change
thisdict["year"] = 1965
x = thisdict.get("year")
print(x) #after the change
v = thisdict.values()
print(v)
items = thisdict.items()
print("Items: ",items) #before the change
#Add a color item to the dictionary by using the update() method
thisdict.update({"curYear": 2026})
print("Update Dict: ",thisdict)
#The pop() method removes the item with the specified key name.
thisdict.pop("curYear")
print(thisdict)
thisdict.popitem()
print(thisdict)
#The del keyword removes the item with the specified key name.
del thisdict["year"]
print(thisdict)
for x in thisdict:
  print("Items:",x)
#Make a copy of a dictionary with the copy() method.
mydict = thisdict.copy()
print(mydict)
thisdict.clear()
print(thisdict)
#nest dict
child1 = {
  "name" : "Emil",
  "year" : 2004
}
child2 = {
  "name" : "Tobias",
  "year" : 2007
}
child3 = {
  "name" : "Linus",
  "year" : 2011
}

myfamily = {
  "child1" : child1,
  "child2" : child2,
  "child3" : child3
}
print(myfamily["child2"]["name"])


#dict () uses
usedict = dict(name = "John", age = 36, country = "Norway")
print(usedict)

