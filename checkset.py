#Sets are used to store multiple items in a single variable.
#A set is a collection which is unordered, unchangeable*, and unindexed.
#Sets cannot have two items with the same value.

thisset = {"apple", "banana", "cherry", "apple"}
print(thisset)
thisset.add("orange")
thisset.remove("banana")
thisset.discard("banana") #Remove "banana" by using the discard() method
print(len(thisset))
print(type(thisset))
print("apple" in thisset)
for x in thisset:
  print(x)

#Add elements from tropical into thisset
tropical = {"pineapple", "mango", "papaya"}
thisset.update(tropical)
print(thisset)
thisset.clear()
print(thisset)


print("------Imp Operations------")
a = {1, 2, 3}
b = {3, 4, 5}
c = a.union(b)
print(c) #same as | uses
print(a | b)             # union: {1, 2, 3, 4, 5}
print(a & b)             # intersection: {3}
print(a - b)             # difference: {1, 2}