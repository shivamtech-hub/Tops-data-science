# DEF FUNCTION:- A def function in Python is used to create a function. A function is a reusable block of code that performs 
# a specific task.  We can create it once and call it multiple times whenever needed.
# def function :- A function in Python is a reusable block of code that performs a specific task.
#  We use the def keyword to define a function and call it whenever required.

def salary_cal(salary,bonus,tax):
    print(salary+bonus-tax)

salary_cal(20000,2000,1000)

# 1. Basic Syntax of def Function

def bdaywish(x):
    print(f"Happy Birthday {x}")
    print(f"Wish You All The Best")

bdaywish("Shivam")

def function_name():
    print("Hello World")
function_name()

# 2. Arithmetic Operations Using def Function

# A. Addition
def  addition(a,b):
    result = a + b
    print("addition:",result)
addition(10, 20)

# B. Subtraction

def subtraction(a,b):
    result = (a - b)
    print("subtraction:",result)
subtraction(50,20)


# C. Multiplication

def multiplication(a,b):
    result = (a*b)
    print("multiplication:",result)
multiplication(80,5) 

# D. Division

def division(a,b):
    result = (a/b)
    print("Division:",result)
division(95,16)

# E. Percentage

def percentage(total,obtained):
    result = (obtained/total)*100
    print("percentage:",result,"%")
percentage(500,400)


# 3. What are Arguments and Parameters?

# Parameter: A variable written inside the function definition.
# Argument: An actual value passed when calling the function.

def student(name,age):
    print("name:",name)
    print("age:",age)
student("shivam",22)

# 1. Positional Arguments

def student(name,age):
    print(name,age)
student("shivam",22)

# 2. Keyword Arguments

def student(name,age):
    print(name,age)

student(age=22,name="shivam")


# 3. Default Arguments

def student (name,city="surat"):
    print(name,city)

student("shivam")

# *4. Variable-Length Arguments (args)

def addition(*number):
    print(sum(number))
addition(10,20,30,40,50,60)


# **5. Keyword Variable-Length Arguments (kwargs)

def employee(**details):
    print(details)
employee(name="shivam",salary=30000,city="surat")


## 4. Return Function in Python

def addition(a,b):
    return a + b
result = addition(10,20)
print("result:",result)


def addition(a,b):
    return a + b
def multiplication(a , b):
    return(a * b)
x = addition(10,20)
y = multiplication(x,2)
print(y)


# Example 1: Employee Salary Calculation

def salary_calculation(basic_salary,bonus):
    total_salary =  basic_salary+ bonus
    return total_salary
salary = salary_calculation(25000,5000)
print("total salary:",salary)

# Example 2: Employee Bonus Calculation


def bouns(salary,percentage):
    total_bonus = salary* percentage/100
    return total_bonus
result = bouns(30000,10)

print("employee_bonus:",result)

# Example 3: Online Shopping Discount

def discount(price,discount_percent):
    amount = price*discount_percent/100
    final_price = price - amount
    return final_price
result = discount(5000,20)

print("final price:", result)


# Example 4: Employee Performance

def  performance(sales):
    if sales >= 100000:
        return "Excellent"
    elif sales >= 50000:
        return "Very Good"
    elif sales >= 30000:
        return "Good"
    else:
        return "Needs Improvement"
result = performance(80000)
print(result) 


#######


def calculate(a , b):
    return a + b, a - b
print(calculate(10,5))


def average(number):
    print(sum(number)/len(number))

avg = average([10,20,30])
print(avg)


def add(a , b):
    return a+ b
x = add(10,20)
y = add(5,10)

print(x + y)

def greet(name):
    print("Hello",name)

greet("Python")
greet("Sql")


def percentage(total ,marks):
    per = (marks/total)*100
    print(per)
percentage(500,420)


def percentage(total,marks):
    per = (marks/total)*100
    return per
percentage(500,420)

result = percentage(500,420)
print(result > 80)

def bonus(salary):
    return(salary* 0.10)
emp_bonus = bonus(50000)
print(emp_bonus + 1000)

# Example 1: Addition

def add(a , b):
    return a + b
print(add(10 ,20))

add = lambda a,b: a + b

print(add(20,20))

# Example 2: Subtraction

sub = lambda a, b: a - b

print(sub(50,40))

# Example 3: Multiplication

mul = lambda a, b: a * b

print(mul(40,4))

# Example 4: Division

div = lambda a, b: a/b

print(div(100,25))


# Example 5: Percentage

percentage = lambda obtained, total:(obtained / total)*100

print(percentage(450,500))

# Example 6: Square of a Number

square = lambda x: x*x

print(square(5))

# Example 7: Even or Odd

check = lambda x: "Even" if x % 2 == 0 else "Odd"

print(check(10))
print(check(7))

# 4. Lambda with Multiple Arguments

calculate = lambda a,b ,c: a + b + c

print(calculate(10,20,30))


# 4. Lambda with Multiple Arguments

# Python mein Lambda ko map(), filter() aur sorted() ke saath bhi use kar sakte hain.

# A. Lambda with map()

numbers = [1,2,3,4,5]
result = list(map(lambda x: x * 2, numbers))

print(result)

# B. Lambda with filter()

numbers = [10,15,20,25,30,35]
result = list(filter(lambda x: x > 20, numbers))

print(result)

# C. Lambda with sorted()

employees = [("Rahul",30000),("Amit",50000),("Ashish",40000)]

result = sorted(employees,key=lambda x: x[1])

print(result)


# Company gives employees a 10% bonus.

bonus = lambda salary: salary + (salary *10 / 100)

print(bonus(50000))

# Example 2: Employee Performance

performance = lambda marks: "Pass"if marks >= 40 else "Fail"

print(performance(75))
print(performance(60))
print(performance(30))

# Example 3: Product Discount

discount = lambda price: price - (price* 20 / 100)

print(discount(1000))

