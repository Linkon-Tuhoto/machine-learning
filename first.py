name = "Linkon"
age = 35
score = 95.5
print(f"My name is {name} and am {age} years old. i scored {score}")

#Spacing should be the same, else it will result to an error- identation
if 5 > 2:
    print("Five is greater than two!");
#Comments is commented using #

#Variables
x=5
y="Hello"
print(x)
#variable type
print(type(y))
#variables are case sensitive

#string slicing 
a = " Hello, world"
#front slicing
print(a[:3])
#back slicing
print(a[3:])
#uppercase
print(a.upper())
#lowecase
print(a.lower())
#removing white spaces
print(a.strip())
#string replacing
print(a.replace("H", "J"))
#string split
print(a.split(","))
#string concatenation
c="Hello"
d="World"
e= c + d
f=c + " " + d
print(e)
print(f)
#string format
age = 24
txt = f"My name is Linkon my age is {age}"
print(txt)
#escape characters
my= "Kenya is a \"good\" country"
print(my)

#BOOLEANS
print(200> 20)
print(200 < 20)
print(30 == 30)
#printing if bool is true or false
print(bool("Kamau"))
print(bool(25))

#Lists
mylist = ["apple", "red", "goat", "pupil", "mine"]
print(len(mylist))
#accessing list by item
print(mylist[3])
#range of indexes
print(mylist[1:3])
#changing items
mylist[1]="soda"
print(mylist)
#changing range of items
mylist[0:2] = ["kamaa", "mbwa"]
print(mylist)

def greet(name):
    return f"Hello, {name}! Welcome to Python."
print(greet("Developer"))

#TUPLES
this = ("apple", "orange", "banana")
print(this)
#Not amust they have parenthesis
this1= "apples", "oranges", "bananas"
print(len(this1))
#Acess tuples
print(this[0])

#update tuples

#g = ("kuku", "man", "kemu")
#h = list(g)
#h[1] = "cup"
#g = tuple(h)
#print(g)

#adding
i = ("let", "kuja", "not")
j = list(i)
j.append("orange")
i = tuple(j)
print(i)