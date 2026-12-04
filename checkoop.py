# What is OOP?
# Python is an object-oriented language, allowing you to structure your code using classes and
# objects for better organization and reusability.

#Advantages of OOP
# Provides a clear structure to programs
# Makes code easier to maintain, reuse, and debug
# Helps keep your code DRY (Don't Repeat Yourself)
# Allows you to build reusable applications with less code


#Class: A Class is like an object constructor, or a "blueprint" for creating objects.
#Object: Each object is independent and has its own copy of the class properties.
class MyClass:
  x = 5

p1 = MyClass()
print(p1.x)

del p1 #Delete the p1 object.

p2 = MyClass()
print(p2.x)

#class definitions cannot be empty, but if you for some reason have a class definition with no content, put in the pass statement to avoid getting an error.
class PersonPass:
  pass

# __init__() Method
#All classes have a built-in method called __init__(), which is always executed when the class is being initiated.
#The __init__() method is called automatically every time the class is being used to create a new object.
#Use self to access class properties.

class User:
  def __init__(self, name, age):
    self.name = name
    self.age = age

  def printname(self):
    print(self.name)
    
  def get_age(self):
    return self.age

p1 = User("Email", 36)
print(p1.name)
print(p1.age)
p1.printname()


class Calculator:
  def add(self, a, b):
    return a + b

  def multiply(self, a, b):
    return a * b

calc = Calculator()
print(calc.add(5, 3))
print(calc.multiply(4, 7))

#Python Magic Methods in Class
# __init__()	Person(...)	Runs when a new object is created
# __str__()	print(obj), str(obj)	Controls the readable text shown for an object
# __repr__()	repr(obj)	Controls the developer-facing representation
# __eq__()	obj1 == obj2	Controls what "equal" means for the class
# __add__()	obj1 + obj2	Controls what the + operator does
# __len__()	len(obj)	Returns the "length" of an object
# __lt__()	obj1 < obj2	Controls how objects are ordered when compared or sorted
# __contains__()	item in obj	Controls what the in operator checks
# __call__()	obj(...)	Lets an object be called like a function

#Inner Class
class Outer:
  def __init__(self):
    self.name = "Outer"

  class Inner:
    def __init__(self):
      self.name = "Inner"

    def display(self):
      print("Hello from inner class")

outer = Outer()
inner = outer.Inner()
inner.display()

#Inheritance
print("-----Inheritance---------")
#Inheritance allows us to define a class that inherits all the methods and properties from another class.

class Person:
  def __init__(self, fname, lname):
    self.firstname = fname
    self.lastname = lname

  def printname(self):
    print(self.firstname, self.lastname)

x = Person("John", "Doe")
x.printname()   


class Student(Person):
  def __init__(self, fname, lname, year):
    super().__init__(fname, lname)
    self.graduationyear = year

std = Student("Mike", "Olsen", 2019)
print("Welcome", std.firstname, std.lastname, ", Your Gaduation Year:", std.graduationyear)

#PolyMorphism
print("-----PolyMorphism---------")
#The word "polymorphism" means "many forms", and in programming it refers to methods/functions/operators with 
#the same name that can be executed on many objects or classes.
class Vehicle:
  def __init__(self, brand, model):
    self.brand = brand
    self.model = model

  def move(self):
    print("Move!")

class Car(Vehicle):
  pass

class Boat(Vehicle):
  def move(self):
    print("Sail!")

class Plane(Vehicle):
  def move(self):
    print("Fly!")

car1 = Car("Ford", "Mustang")       #Create a Car object
boat1 = Boat("Ibiza", "Touring 20") #Create a Boat object
plane1 = Plane("Boeing", "747")     #Create a Plane object

for x in (car1, boat1, plane1):
  print(x.brand)
  print(x.model)
  x.move()

#Encapsulation
print("-----Encapsulation---------")
#It means keeping data (properties) and methods together in a class, while controlling how the data can be accessed from outside the class.


p1 = User("Tobias", 25)
print("Age:",p1.get_age())