#If else statement
print("-------If Else Statement--------")
age=28
if age >= 18:
 print("You are eligible to vote")
else:
 print("You are not eligible to vote")

 #ladder If statement
 print("-------Ladder If Else Statement--------")
marks = 85
if marks >= 90:
    print("Grade A")
elif marks >= 75:
    print("Grade B")
elif marks >= 50:
    print("Grade C")
else:
    print("Fail")

#Loops
print("-------For Loop with break/continue--------")
for i in range(1, 6, 2):
      if i == 5:
        break       #continue
      print(i, end=" ")

print("-------While Loop--------")
i = 1
while i <= 5:
    print(i)
    i += 1