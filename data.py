
b=input("enter your name:")
print("welcome:",b)
print(type(b))

age=int(input( "enter your age:"))
print(type(age))
print(age)

marks=float(input("enter your marks:"))
print(type(marks))
print(marks)
  
collage=input("enter your collage name:")
roll_no=int(input("enter your roll_no:" ))  
marks=int(input("enter your marks:"))
print(type(marks))
print(type(roll_no))
print(type(collage))

#concatination
a="hello"
b="world"
print(a,b)
print(a+" "+b)
print(a,b)


a="45"
b="61"
print(a+b)

#type casting /type conversion
#data type
#conversion of one data type
a="4"
aa="5"
print(int(a)*(int(aa)))

#implicit:
a= 10
print(type(a))
b= 3.5
print(type(b))
print(a+b) #int + float=float

#explicit:
#user manually defines the datatypes
a= int(input("enter your value of a:"))
b= int(input("enter your value of b:"))
print(type(a))
print(type(b))
print(a+b)

#string
a="hello"
b="world"
print(a+b)

#string indexing
a="akash"
print(a[-4])

b="my name is akash"
print(b[0:5])

#string len
name="rahul"
print(len(name))

#string repetition
word = "hi"
print((word + " ")*3)

#string methods function
#len(): length of string
str1="hello"
print(len(str1))

#title()
str1="hELLO wORLD"
print(str1.title())

#lower
str1 = "hello World"
print(str1.lower())

#upper
str = "akash kumar"
print(str.upper())

#count ( string, start index, end index)
str1 = "Hello World! Hello Hello"
print(str1.count("Hello"))

str2="akash kumar! akash kumar"
print(str2.count(akash,2,6))

#join()
str1 = "HelloWorld"
str2 = "-"
print(str2.join(str1))

#split() -> spaces , list =[]
str1= "india is a great country"
print(str1.split())

#endswith() =t/float
str1 ="hello world"
print(str1.endswith("d"))

#startswith
str1 = "akash kumar"
print(str1.startswith("p"))

 #Create a Student Information program that takes Name, Roll Number, and Marks from the user and prints them properly
 name=input("enter your name:")
 roll-no=int(input("enter your roll-no:"))
 marks=int(input("enter your marks:"))
 print("name")
 print("roll-no")
 print("marks")

# STRING SLICING
text = ("programing:")
print(text[1:11])

name=("akash")
print(name[:4])
## Negative Index Slicing
python=("language")
print(python[-6:])

# Slicing with Step
# step = skipping
# string[start : end : step]
name=("my name is akash kumar:")
print(name[1:2:7])

python=("hello world")
print(pyhton[:2:])

## Practice Questions:


#Print first 3 characters of "Python"
text=("python")
print(text[:4])
#Print last 4 characters of "Programming"
text=("programming")
print(text[:5])
#Print characters from index 2 to 5 of "Computer"
text=("computer")
print(text[2:5])
#Reverse the string "Hello"
text=("hello")
print(text[::-1])
#Print every second character of "Developer"
text=("developer")
print(text[2:2])

#f- string
name=input("enter your name:")
age=int(input("enter your age:"))
print(f "my name is {name} and i am {age} year old")

## Format():
name="akash"
age=20
print(f "my name is {name} and i am {age} year old".Format(name=name,age=age))

name  = "akash"
roll-no=238959
marks=56
print( f "my name is {name} and my roll-no is {roll-no} and marks is {marks}". format (name=name,roll-no=roll_no ,marks=marks) )


