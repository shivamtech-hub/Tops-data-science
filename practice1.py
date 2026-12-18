
x,y,z = "Orange","Banana","Cherry"

print(x)
print(y)
print(z)

x=y=z="Orange"

print(x)
print(y)
print(z)

print("hello python")

print("hello","python","and","sql",sep="-")
print("hello","python","java","sql",sep="&")

course = "python"
place = "pune"
print(f"I am learning {course} at {place}")

print("I am learning {} at {}".format(course,place))

print(course,end="-")
print(place)

name = "purvi"
course = "python"

print("My name is " + name + " and I am learning " + course)

text = "122354859"
print(text)
print(type(text))

list = [10,20,30,40,40,50,50]
print(list)
tuple = (10,20,30,40,40,50,50)
print(tuple)
set = {10,20,30,40,50,50,50,40,30}
print(set)
dict = {"name":"purvi","course":"python","place":"pune"}

age = 25.58
print(age)
print(type(age))

name = "python"
print(name)
print(type(name))


## list

fruits = ["Apple","Banana","Mango","Cherry"]
print(fruits)

number = [10,20,30,40,50]
print(number)

number = [10,20,30]
number[1] = 50
print(number)

fruits = ["Apple","Banana","Mango"]
print(fruits[0])
print(fruits[1])

numbers = [10,20,30,40,50,60,70]
print(numbers[0:4])
print(numbers[1:7])

# A variable is a name used to store data in a program. It allows us to access and modify data

# A dictionary is a collection of data stored in key-value pairs. It is ordered, changeable (mutable), and keys must be unique.

# A set is a collection of unique items. It is unordered, changeable (mutable), and does not allow duplicate values.{}.

# A tuple is a collection of multiple items. It is ordered, unchangeable (immutable), and allows duplicate values.().

# A list is a collection of multiple items stored in a single variable. It is ordered, changeable (mutable), 
# and allows duplicate values.[].

# def is a keyword used to create or define a function. A function is a block of reusable code that performs a specific task.

# A lambda function is a small anonymous function in Python that is defined using the lambda keyword.

# The return statement is used inside a function to send a result back to the place where the function was called.


# class and object:- your first class in python program use a real world example : a student in a school.
#class = student_id card design
# the design defines what infromation a student_id has : name, age, class, roll_no, school_name, etc.

class student_form:
    pass

s1 = student_form()
s2 = student_form()
s3 = student_form()

s1.name = "amit"
s2.name = "shivam"
s3.name = "priya"

print(s1.name)
print(s2.name)
print(s3.name)


## self and __init__() :- self is a reference to the current instance of the class.
#  It is used to access variables and methods associated with the current object.  
# __init__() is a special constructor method in python that sets up a new object starting with the class.

class student_form:
    def __init__(self,name,course,city,email):
        self.name = name
        self.course = course
        self.city = city
        self.email = email

s1 = student_form("shivam","python","surat","shivam@gmail.com")
s2 = student_form("amit","python","mumbai","amit@gmail.com")
s3 = student_form("priya","python","delhi","priya@gmail.com")

print(s1.name,s1.course,s1.city,s1.email)


## Attribute - storing information on objects:- 


class stuudent_form:
    def __init__(self,name,course,city,email):
        self.name = name
        self.course = course
        self.city = city
        self.email = email
    def display__details(self):
        print(self.name)
        print(self.course)
        print(self.city)
        print(self.email)

s1 = stuudent_form("shivam","python","surat","shivam@gmail.com")
s1.display__details()


## class and object:-


class student:

   name = "Shivam"
   age = 22
   course = "Data science"

s1 = student()

print(s1.name)
print(s1.age)
print(s1.course)



class Employee:
    emp_id = 101
    name = "Shivam"
    department = "IT"
    salary = 50000
    city  = "surat"
    experience = 5

emp1 = Employee()

print("employee id:",emp1.emp_id)
print("employee name:",emp1.name)
print("employee department:",emp1.department)
print("employee:",emp1.salary)
print("employee:",emp1.city)
print("employee:",emp1.experience)

# Create multiple objects

class Employee:
    company = "TCS"

emp1 = Employee()
emp2 = Employee()
emp3 = Employee()

emp1.name = "Shivam"
emp1.department = "HR"
emp1.salary = 40000
emp1.city = "surat"

emp2.name = "Amit"
emp2.department = "IT"
emp2.salary = 50000
emp2.city = "Mumbai"

emp3.name = "Priya"
emp3.department = "DS"
emp3.salary = 70000
emp3.city = "Ahemdabad"

print(emp1.name,emp1.department,emp1.salary,emp1.city)
print(emp2.name,emp2.department,emp2.salary,emp2.city)
print(emp3.name,emp3.department,emp3.salary,emp3.city)


## self :- self represents the current object of a class. It is used to access the attributes and methods of that object.
# self current object ko represent karta hai. Iski help se hum object ki information ko store aur access kar sakte hain.


class Employee:
    def display(self):
        print("Employee Details")

emp1 = Employee()
emp1.display()


## __init__:- __init__() is a special method that automatically executes when an object is created.
#  It is used to initialize object attributes.
## Jab bhi hum class ka object create karte hain, __init__() automatically call hota hai. 
# Iska kaam object ki starting information store karna hota hai.

class Employee:
    def __init__(self,name,department,salary):
        self.name = name
        self.department = department
        self.salary = salary

emp1 = Employee("Shivam","IT",60000)

print(emp1.name,emp1.department,emp1.salary)


class Employee:
    def __init__(self,name,department,salary):

        self.name = name
        self.department = department
        self.salary = salary

emp1 = Employee("shivam","Finance",70000)
emp2 = Employee("Abishek","HR",50000)
emp3 = Employee("Priya","IT",60000)

print(emp1.name,emp1.department,emp1.salary)
print(emp2.name,emp2.department,emp2.salary)
print(emp3.name,emp3.department,emp3.salary)

## display() is a user-defined method used to display the information stored in an object.
## display() ka use object ke andar stored information ko print karne ke liye hota hai.

class Employee:
    def __init__(self,name,department,salary):
        self.name = name
        self.department = department
        self.salary = salary
    def display(self):

        print("Name:",self.name)
        print("Department:",self.department)
        print("salary:",self.salary)

emp1 = Employee("Shivam","IT",40000)

emp1.display()


# Real Company Example – Employee Management System

class Employee:
    def __init__(self,emp_id,name,department,salary):

        self.emp_id = emp_id
        self.name = name
        self.department = department
        self.salary = salary

    def display(self):

        print("Employee ID:",self.emp_id)
        print("Employee.Name:",self.name)
        print("Department:",self.department)
        print("Salary:",self.salary)


emp1 = Employee(201,"Shivam","IT",50000)
emp2 = Employee(202,"Ashish","Hr",40000)
emp3 = Employee(203,"Priya","Finance",60000)

emp1.display()
emp2.display()
emp3.display()


## Attribute:- An attribute is a variable that stores information or properties related to a class or an object.


class Employee:
    def __init__(self,emp_id,name,department,salary,city):

        self.emp_id =emp_id
        self.name = name
        self.department = department
        self.salary = salary
        self.city = city

emp1 = Employee(101,"Abhi","DA",50000,"surat")
emp2= Employee(102,"Rohit","DS",60000,"Vadodara")
emp3 = Employee(103,"Aryan","HR",40000,"Rajkot")
emp4 = Employee(104,"Raj","Finance",55000,"Mumbai")

print(emp1.emp_id)
print(emp1.name)
print(emp1.department)
print(emp1.salary)
print(emp1.city)

print(emp2.emp_id)
print(emp2.name)
print(emp2.department)
print(emp2.salary)
print(emp2.city)

print(emp3.emp_id)
print(emp3.name)
print(emp3.department)
print(emp3.salary)
print(emp3.city)

print(emp3.emp_id)
print(emp3.name)
print(emp3.department)
print(emp3.salary)
print(emp3.city)

# Type of Attribute:- Python OOP (Object-Oriented Programming) mein 2 main types of attributes hote hain.
# 1. Instance Attributes
# 2. Class Attributes

# 1. Instance Attributes:- Instance attributes are variables that belong to individual objects.
#  Each object can have different attribute values.
# Hinglish: Instance attributes har object ki apni information store karte hain.
#  Jaise har employee ka name, salary aur department different hota hai.

class Employee:
    def __init__(self,emp_id,name,department,salary):
         self.emp_id = emp_id
         self.name = name
         self.department = department
         self.salary = salary
emp1 = Employee(201,"Shivam","IT",40000)
emp2 = Employee(202,"Abhi","HR",45000)
emp3 = Employee(203,"Priya","Finance",60000)

print(emp1.emp_id,emp1.name,emp1.department,emp1.salary)
print(emp1.emp_id,emp2.name,emp2.department,emp2.salary)
print(emp3.emp_id,emp3.name,emp3.department,emp3.salary)

# 2. Class Attributes :- Class attributes are variables defined inside a class and shared by all objects of that class.
#   Hinglish: Class attribute ki value sabhi objects ke liye common hoti hai.


class Employee:

    company = "TCS"
    country = "India"

    def __init__(self, name, salary):

        self.name = name
        self.salary = salary

emp1 = Employee("Shivam", 50000)
emp2 = Employee("Amit", 40000)
emp3 = Employee("Priya", 70000)

print(emp1.company)
print(emp2.company)
print(emp3.company)

