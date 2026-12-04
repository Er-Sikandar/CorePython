#DateTime Format
# %a	Weekday, short version	Wed	
# %A	Weekday, full version	Wednesday	
# %w	Weekday as a number 0-6, 0 is Sunday	3	
# %d	Day of month 01-31	31	
# %b	Month name, short version	Dec	
# %B	Month name, full version	December	
# %m	Month as a number 01-12	12	
# %y	Year, short version, without century	18	
# %Y	Year, full version	2018	
# %H	Hour 00-23	17	
# %I	Hour 00-12	05	
# %p	AM/PM	PM	
# %M	Minute 00-59	41	
# %S	Second 00-59	08	
# %f	Microsecond 000000-999999	548513	
# %z	UTC offset	+0100	
# %Z	Timezone	CST	
# %j	Day number of year 001-366	365	
# %U	Week number of year, Sunday as the first day of week, 00-53	52	
# %W	Week number of year, Monday as the first day of week, 00-53	52	
# %c	Local version of date and time	Mon Dec 31 17:41:00 2018	
# %C	Century	20	
# %x	Local version of date	12/31/18	
# %X	Local version of time	17:41:00	
# %%	A % character	%	
# %G	ISO 8601 year	2018	
# %u	ISO 8601 weekday (1-7)	1	
# %V	ISO 8601 weeknumber (01-53)	01
print("--------Date Format---------")
import datetime

d = datetime.datetime(2018, 6, 1)
print(d.strftime("%B"))

#Math Funs
#The min() and max() functions can be used to find the lowest or highest value in an iterable:
print("--------Maths---------")

import math
x = min(5, 10, 25)
y = max(5, 10, 25)
print(x)
print(y)
#The abs() function returns the absolute (positive) value of the specified number.
pos = abs(-7.25)
print(pos)
#Return the value of 4 to the power of 3 (same as 4 * 4 * 4):
p = pow(4, 3)
print(p)
sqrt = math.sqrt(64)
print(sqrt)
c = math.ceil(1.4)
f = math.floor(1.4)
print(c) # returns 2
print(f) # returns 1
pi = math.pi
print(pi)


#JSON
#JSON is a syntax for storing and exchanging data.
#JSON is text, written with JavaScript object notation.
print("--------JSON---------")

import json

myJson =  '{ "name":"John", "age":30, "city":"New York"}'
parseJson = json.loads(myJson)
print("Json Age:",parseJson["age"])
dmp = json.dumps(myJson)
print(dmp) # the result is a JSON string:
#Use the sort_keys parameter to specify if the result should be sorted or not:
json.dumps(myJson, indent=2, sort_keys=True)
print(myJson)

#RegEx
#A RegEx, or Regular Expression, is a sequence of characters that forms a search pattern.
#RegEx can be used to check if a string contains the specified search pattern.
#Python has a built-in package called re, which can be used to work with Regular Expressions.
print("--------RegEx---------")

import re

txt = "The rain in Spain"
regtxt = re.search("^The.*Spain$", txt)
print(regtxt.group())
regfind = re.findall("ai", txt)
print(regfind)
regfind2 = re.findall("Portugal", txt)
print(regfind2)
regsplit = re.split("\s", txt, 1)
print(regsplit)
regSub = re.sub("\s", "9", txt)
print(regSub)


#PIP
#PIP is a package manager for Python packages, or modules if you like.
#If you do not have PIP installed, you can download and install it from this page: https://pypi.org/project/pip/

print("--------PIP---------")

#import camelcase

#c = camelcase.CamelCase()
#txt = "hello world"
#print(c.hump(txt))

#try-Catch
#The try block lets you test a block of code for errors.
#The except block lets you handle the error.
#The else block lets you execute code when there is no error.
#The finally block lets you execute code, regardless of the result of the try- and except blocks.
print("--------Try-Catch---------")
try:
  print(t) # t not init
except:
  print("An exception occurred")

try:
  print(t)
except NameError:
  print("Variable t is not defined")
except:
  print("Something else went wrong")

try:
  print(t)
except:
  print("Something went wrong")
finally:
  print("The 'try except' is finished")


try:
  print("Hello")
except:
  print("Something went wrong")
else:
  print("Nothing went wrong")

#To throw (or raise) an exception, use the raise keyword
e = -1
#if e < 0:
 # raise Exception("Sorry, no numbers below zero")


# Python None
#None is a special constant in Python that represents the absence of a value.
#Its data type is NoneType, and None is the only instance of a NoneType object.
print("--------None---------")
n = None
print(n)
print(type(n))


#Next Topic Python Virtual Environment
#python3 --version
#sudo apt update
#sudo apt install python3.8-venv
#sudo apt install python3-venv
#python3 -m venv myenv //its not working

