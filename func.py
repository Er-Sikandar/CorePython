def greet():
    print("Hello Sikandar")
greet()

#Default Arg
print("--------Default Args---------")
def greetDef(name="Sikandar"):
    print(f"Hello {name}")

greetDef()
greetDef(name="Rahul") # with arg names

#Boolean return
def checkEvenOdd(n):
  if n%2 == 0:
    return 1
  else:
    return 0
print("Number is Even: ",checkEvenOdd(4))
def checkEvenOdd2(n):
  return n%2 == 0
print("Number is Even: ",checkEvenOdd2(4))

#Return Type
print("--------**Return Type Fun---------")
def add(a, b):
    return a + b
result = add(10, 20)
print("Res: ",result)

#Variable-length arguments (*args) 
#Use *args when you don't know how many positional arguments will be passed.
print("--------*args Fun---------")
def total(*numbers):
    result = 0
    for num in numbers:
        result += num
    return result

print(total(10, 20))
print(total(10, 20, 30))

#Keyword variable-length arguments (**kwargs) 
#Use **kwargs to accept multiple named arguments.
print("--------**kwargs Fun---------")
def student(**details):
    for key, value in details.items():
        print(key, ":", value)

student(name="Sikandar", age=28, city="Delhi")

# Lambda fun
#A lambda is a small anonymous function.
print("--------Labda Fun---------")
def square(x):
    return x * x

print(square(5))

#Multiple return values
#Python can return multiple values using a tuple.
def calculate(a, b):
    return a + b, a - b, a * b

sum_value, difference, product = calculate(10, 5)

print(sum_value)
print(difference)
print(product)