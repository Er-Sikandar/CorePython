# [] ----> List
# () ----> Tuples
# {} ----> Set
# {} ----> Dictionary (key with value)
#An array is a special variable, which can hold more than one value at a time.
carsArr = ["Ford", "Volvo", "BMW"]
arr = carsArr[0]
print(arr)

#List here
mylist = ["apple", "banana", "cherry"]
print(mylist)
print(mylist[0])
print(mylist[-1]) #pick item oposit site (Right Side if - index)
print(mylist[:])
print(mylist[:2]) # cur pos before all item
print(mylist[1:])# cur pos after all item
print(mylist[-3:-1]) #range between index for items
print(type(mylist))
print(len(mylist))
for frt in mylist:
    print(frt)

if "apple" in mylist:
  print("Yes, 'apple' is in the fruits list")

mylist[1] = "blackcurrant" # change list item

thislist = list(("apple", "banana", "cherry")) # note the double round-brackets (constructor list)
print(thislist)
#Change the values "banana" and "cherry" with the values "blackcurrant" and "watermelon":
thislist[1:3] = ["blackcurrant", "watermelon"] #if index minimum compare new vales then repace and add items
thislist.append("orange") #add new fresh item
thislist.insert(1, "pineapple")
thislist.remove("blackcurrant") #Remove the blackcurrant
print(thislist)
#extend List
firstList = ["1", "2", "3"]
secList = ["4", "5", "6"]
firstList.extend(secList)
print(firstList)
firstList.pop(1) #Remove the second item
print(firstList)
firstList.pop() #in last one item remove
print(firstList)


fruits = ["apple", "banana", "cherry", "kiwi", "mango"]
newlist = [x for x in fruits if "a" in x] #if exist a in item then collect in new list
print(newlist)

sortlist = ["orange", "mango", "kiwi", "pineapple", "banana"]
sortlist.sort()
print(sortlist)
sortlist.sort(reverse = True)
print(sortlist)
sortlist.sort(key = str.lower)
print(sortlist)
sortlist.reverse()
print(sortlist)

clist = ["apple", "banana", "cherry"]
newCopylist = clist.copy()
print(newCopylist)


list1 = ["a", "b", "c"]
list2 = [1, 2, 3]
list3 = list1 + list2
print("List Join: ",list3)


#List is a collection which is ordered and changeable. Allows duplicate members.
#Tuple is a collection which is ordered and unchangeable. Allows duplicate members.
#Set is a collection which is unordered, unchangeable*, and unindexed. No duplicate members.
#Dictionary is a collection which is ordered** and changeable. No duplicate members.