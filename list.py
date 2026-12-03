mylist = ["apple", "banana", "cherry"]
print(mylist)
print(mylist[0])
print(mylist[-1]) #pick item oposit site (Right Side if - index)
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
print(thislist)


#List is a collection which is ordered and changeable. Allows duplicate members.
#Tuple is a collection which is ordered and unchangeable. Allows duplicate members.
#Set is a collection which is unordered, unchangeable*, and unindexed. No duplicate members.
#Dictionary is a collection which is ordered** and changeable. No duplicate members.