# Print multi values here
name="Sikandar"
age=28
print(name, age)
print("--------Print Pattern---------")
print("My name is", name, "and my age is", age)
print(f"My name is {name} and my age is {age}")
# Check data Type here
print("--------Type Casting---------")
y = int(2.8) # y will be 2
z = int("3") # z will be 3
y = float(2.8)   # y will be 2.8
z = float("3")   # z will be 3.0
x = str("s1") # x will be 's1'
y = str(2)    # y will be '2'

# Check data Type here
print("--------Check Type---------")
print(type(name))
print(type(age))

# Take Input here
print("--------Take Input---------")
name = input("Enter your name: ")
print("Welcome", name)
age = int(input("Enter your age: "))
print("Your age is:", age)

#Multiple variable
print("--------Multi Vars---------")
x, y, z = "Orange", "Banana", "Cherry"
print(x)
print(y)
print(z)
x = y = z = "Orange"
print(x)
print(y)
print(z)
fruits = ["apple", "banana", "cherry"]
x, y, z = fruits
print(x)
print(y)
print(z)
x = "Python "
y = "is "
z = "awesome"
print(x + y + z)

# Operatores here
print("--------Operatoes Operand---------")
a = 10 
b = 5
print(a + b)  # Addition: 30
print(a - b)  # Subtraction: 10
print(a * b)  # Multiplication: 200
print(a / b)  # Division: 2.0
print(a % b)  # Modulus: 0
print(a ** b) # Power
print(a // b) # Floor division: 2

print(a == b)  # False
print(a != b)  # True
print(a > b)   # True
print(a < b)   # False
print(a >= b)  # True
print(a <= b)  # False