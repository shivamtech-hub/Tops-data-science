
# class:- A class is a blueprint or template used to create objects. It defines properties (variables) and behaviours (functions).

# Practical Example: Car ek class hai. Car ke andar name, color, speed properties ho sakti hain.

# Object:- An object is an instance of a class. It contains data and can use the functions defined inside the class.
# Object, class ka real example hota hai.
# For example:
#- Class = Car
#- Object 1 = BMW
#- Object 2 = Audi
#- Object 3 = Tata

class Car:
    def __init__(self,name,color,speed):
        self.name = name
        self.color = color
        self.speed = speed

car1 = Car("BMW", "Red", 200)
car2 = Car("Audi", "Blue", 220)
car3 = Car("Tata", "Green", 180)

car1.name = "BMW"
car1.color = "Red"
car1.speed = 200


class Car:

    def car_details(self, name, color):
        print("Car Name:", name)
        print("Car Color:", color)




car1 = Car()
car2 = Car()

car1.car_details("BMW", "Black")

car2.car_details("Audi", "White")


class Employee:
    def employee_details(self,name,age,department):
        self.name = name
        self.age = age
        self.department = department

    def display_details(self):
        print("Employee Name:",self.name)
        print("Employee age:",self.age)
        print("Employee department:",self.department)

emp1 = Employee()
emp1.employee_details("john",30,"IT")

emp1.display_details()

# __init__():- Initialize – Constructor:- A constructor is a special method that automatically runs when an object is created.

class student:
    def __init__(self,name,subject,marks):
        self.name = name
        self.subject = subject
        self.marks = marks
    def display_details(self):
        print("student name:",self.name)
        print("student subject:",self.subject)
        print("student marks:",self.marks)

s1 = student("Shivam","Python",90)
s1.display_details()

# self – Current Object:- Self refers to the current object of a class.

class student:
    def __init__(self,name,student_id,marks):
        self.name = name
        self.student_id = student_id
        self.marks = marks
    def display_details(self):
        print("student name:",self.name)
        print("student id:",self.student_id)
        print("student marks:",self.marks)

s1 = student("Shivam", "S001", 90)
s1.display_details()

# Instance Method:- A method that works with object variables using self is called an instance method.

class employee:
    def salary(self,amount):
        print("salary:",amount)

e1 = employee()
e1.salary(50000)

# Class Variable :- A variable shared by all objects of a class is called a class variable.

class employee:
    company_name = "ABC com"
    def __init__(self,name,age):
        self.company_name = employee.company_name
        self.name = name
        self.age = age

e1 = employee("shivam",30)
print("company name:",e1.company_name)
print("Employee Name:",e1.name)
print("Employee age:",e1.age)


class employee:
    company = "Google"
   
    def show(self):
        print(self.company)
e1 = employee()
e2 = employee()

e1.show()
e2.show()

# Class Method

class employee:
    company = "Google"
   
    @classmethod
    def show(cls):
        print(cls.company)

employee.show()  # Output: Google

# Static Method:- A static method is a method that does not require self or cls.

class employee:
    @staticmethod
    def show():
        print("This is a static method.")

print(employee.show())  # Output: This is a static method.

class Calculator:
    @staticmethod
    def add(a,b):
        return a+b
print(Calculator.add(5,40))

## super() :- The super() function is used to call a method from the parent class in a child class.

class Parent:
    def show(self):
        print("Parent class")

class Child(Parent):
    def display(self):
        super().show()
        print("Child class")

ch = Child()
ch.display()


class employee:
   
    def display(self,emp_id,name,department,salary):
        self.emp_id = emp_id
        self.name = name
        self.department = department
        self.salary = salary

    def show(self):
        print("Employee ID:",self.emp_id)
        print("Employee Name:",self.name)
        print("Employee Department:",self.department)
        print("Employee salary:",self.salary)

## Creating objects 
emp1 = employee()
emp2 = employee()
emp3 = employee()

## Sorting employee details

emp1.display(101,"Shivam","IT",50000)
emp2.display(102,"Amit","HR",60000)
emp3.display(103,"Priya","Finance",70000)


# printing employee details

emp1.show()
emp2.show()
emp3.show()


## Initialize :- The __init__() method is a special method in python classes. It is called a constructor and is automatically 
# invoked when an object of the class is created. The purpose of the __init__() method is to initialize the attributes of the class.  

## The __init__() method is a special method in Python that automatically executes when an object is created.
#  It is used to initialize the object's attributes.

# Suppose a company hires a new employee.

class Employee:
    def __init__(self,emp_id,name,department,salary,city):

        self.emp_id = emp_id
        self.name = name
        self.department = department
        self.salary = salary
        self.city = city

    def display_datails(self):
        print("Employee Id:",self.emp_id )
        print("Name:",self.name)
        print("Department:",self.department)
        print("salary:",self.salary)
        print("City:",self.city)

emp1 = Employee(201,"Shivam", "IT",50000,"Surat")
emp2 = Employee(202,"Amit","HR",40000,"Mumbai")
emp3 = Employee(203,"Priya","Finance",70000,"Rajkot")
emp4 = Employee(204,"Rohit","HR",60000,"Delhi")
emp5 = Employee(205,"Bhuvi","IT",50000,"Indore")

emp1.display_datails()
emp2.display_datails()
emp3.display_datails()
emp4.display_datails()
emp5.display_datails()

# Q1. Create an Employee class and display employee details.

# class Employee:
#     def __init__(self,emp_id,name,department,salary):
#         self.emp_id = emp_id
#         self.name = name
#         self.department = department
#         self.salary = salary

#     def display(self):
#         print("Employee ID:",self.emp_id)
#         print("Name:",self.name)
#         print("department:",self.department)
#         print("salary:",self.salary)

# emp1 = Employee(101,"Shivam",30000)

# emp1.display()


### 07-12-2026

## type of method in python
# instance method
# class method
# static method

# contractor of python of oops
# self keywords

## Inheritance :- Inheritance is an OOP (Object-Oriented Programming) concept in which one class can acquire the properties/attributes and methods of another class.
## A child class can reuse the code of a parent class.
# Inheritance ka matlab hai ek class dusri class ke attributes aur methods ko use kar sakti hai. Isse hume baar-baar same code likhne ki zarurat nahi hoti.

## Inheritance of advantage:- Code Reusability - Reuse existing code
# Less Code- Avoid writing the same code again
# Easy Maintenance - Easy to update code
# Extensibility - Add new features to existing classes
# Method Overriding - Child class can change parent method behaviour
# Better Structure - Organize code into parent and child classes

## Inheritance of disadvantage:- 

## Types of Inheritance in Python

# 1. Single Inheritance :- One child class inherits from one parent class.
# 2. Multiple Inheritance :- One child class inherits from two or more parent classes.
# 3. Multilevel Inheritance :- A child class inherits from another child class, creating multiple levels.
# 4. Hierarchical Inheritance :- Multiple child classes inherit from one parent class.
# 5. Hybrid Inheritance :- Combination of two or more types of inheritance.

# single inheritance

class father:
    def __init__(self,name,grandfathername,properties):
        self.name = name
        self.grandfathername = grandfathername
        self.properties = properties

class child(father):
    def __init__(self, name, grandfathername, properties,childname):
        super().__init__(name, grandfathername, properties)
        self.childname = childname


    def dis(self):
        print(self.name)
        print(self.grandfathername )
        print(self.properties )


p1 = child("A","B","C","D")
print(p1.properties)
p1.dis()




class father:
    def __init__(self, name, grandfathername, properties):
        self.name = name
        self.grandfathername = grandfathername
        self.properties = properties

    def display(self):
        print("Name:", self.name)
        print("grandfathername:", self.grandfathername)
        print("properties:", self.properties)

class child(father):
    def __init__(self, name, grandfathername, properties, childname):
        super().__init__(name, grandfathername, properties)
        self.childname = childname

p1 = child("abhi", "B", "C", "Junior")

p1.display()
print("Child Name:", p1.childname)

## Inheritance 

class Employee:
    def __init__(self,name,salary):
        self.name = name
        self.salary = salary

    def display(self):
        print("Name:",self.name)
        print("Salary:",self.salary)

class Manager(Employee):

    def department(self):
        print("department: IT")

m1 = Manager("Shivam",50000)

m1.display()
m1.department()


## 1. Single Inheritance

class father:

    def house(self):
        print("Father has a house")

class Son(father):
    def car(self):
        print("Son has a car")

s1  = Son()
s1.house()
s1.car() 


## 2. Multiple Inheritance

class father:
    def property(self):
        print("Father property")

class Mother:
    def jewellery(self):
        print("Mother jewellery")

class child(father,Mother):
    pass

c1 = child()
c1.property()
c1.jewellery()


# 3. Multilevel Inheritance

class  Grandfather:
    def house(self):
        print("Grandfather house")

class Father(Grandfather):
    def car(self):
        print("Father car")

class Son(Father):
    def bike(self):
        print("Son bike")

s1 = Son()
s1.house()
s1.car()
s1.bike()


## 4. Hierarchical Inheritance

class Employee:
    def company(self):
        print("Working in company")

class Manager(Employee):
    def manager(self):
        print("Managing team")

class Developer(Employee):
    def coding(self):
        print("Writing code")

m1 = Manager()
m1.company()
m1.manager()

d1 = Developer()
d1.company()
d1.coding()

## 5. Hybrid Inheritance

class A:
    def show(self):
        print("class A")

class B(A):
    def display(self):
        print("class B")

class C(A):
    def message(self):
        print("class C")

class D(B , C):
    def result(self):
        print("class D")

d1 = D()
d1.show()
d1.display()
d1.message()
d1.result()


## ## Banking System Using Inheritance in Python
# Let's create a real-world Banking Management System using Python OOP and Inheritance.
# Suppose a bank has two types of accounts:
# 1.Saving Account
# 2.Current Account
# Both accounts have common information, such as account number, account holder name, and balance.

class Bank:
    def __init__(self,name,account_number,balance):
        self.name = name
        self.account_number = account_number
        self.balance = balance

    def display(self):
        print("Account Number:",self.account_number)
        print("Account Holder:",self.name)
        print("Balance:",self.balance)

class SavingAccount(Bank):
    def calculate_interest(self):
        interest = self.balance *5 / 100
        print("Interest:",interest)

class CurrentAccount(Bank):
    def withdraw(self,amount):
        if amount <= self.balance:
            self.balance -= amount
            print("Withdraw Amount:",amount)
            print("Remaining Balance:",self.balance)
        else:
            print("Insufficient Balance")

s1 = SavingAccount(105,"Amit",70000)

print("-----SavingAccount-----")
s1.display()
s1.calculate_interest()

c1 = CurrentAccount(106,"Rohit",50000)

print("-----CurrentAccount----")
c1.display()
c1.withdraw(7000)



## 1. IT Company – Employee Management System

class ITEmployee:
    def __init__(self,emp_id,name,department,salary):
        self.emp_id = emp_id
        self.name = name
        self.department = department
        self.salary = salary
    

    def display_details(self):
        print("Employee ID:",self.emp_id)
        print("Name:",self.name)
        print("Department:",self.department)
        print("Salary:",self.salary)
    

class Developer(ITEmployee):
    def Write_code(self):
        print(self.name,"is developing software")
    

class Analyst(ITEmployee):
    def analyze_data(self):
        print(self.name,"is analyzing company data")

    
class Tester(ITEmployee):
    def test_software(self):
        print(self.name,"is testing software")
    
d1 = Developer(101,"Rahul","IT",60000)
a1 = Analyst(102,"Amit","Analytics",50000)
t1 = Tester(103,"Rohit","QA",40000)

print("---Developer details--- ")
d1.display_details()
d1.Write_code()



print("--- Analyst details---")
a1.display_details()
a1.analyze_data()

print("---Tester software---- ")
t1.display_details()
t1.test_software()


### 2. Trading Company – Product Management System

class Product:
    def __init__(self,product_id,name,purchase_price,selling_price):
        self.product_id = product_id
        self.name = name
        self.purchase_price = purchase_price
        self.selling_price = selling_price

    def display_details(self):
        print("Product ID:",self.product_id)
        print("Product Name:",self.name)
        print("Purchase Price:",self.purchase_price)
        print("Selling Price:",self.selling_price)

    def calculate_profit(self):
        profit = self.selling_price - self.purchase_price
        print("Profit:",profit)

class Electronics(Product):

    def warranty(self):
        print(self.name,"has 1 year warranty")

class Clothing(Product):
    def check_size(self):
        print(self.name,"is available size in S, M, L, XL")

class Furniture(Product):
    def delivery_info(self):
        print(self.name,"has free home delivery")

e1 = Electronics(201,"Laptop",4000,5000)
c1 = Clothing(202,"Tshirt",500,800)
f1 = Furniture(203,"Table",3000,4500)

print("--- Electronics---")
e1.display_details()
e1.calculate_profit()
e1.warranty()

print("--- Clothing---")
c1.display_details()
c1.calculate_profit()
c1.check_size()

print("--- Furniture---")
f1.display_details()
f1.calculate_profit()
f1.delivery_info()


## Imagine a trading company that purchases products from suppliers and sells them to customers.
#For example, the company sells:
#- Electronics – Laptop, Mobile, Computer
#- Clothing – Shirt, Jeans, T-Shirt
#- Furniture – Table, Chair, Bed


class TradingCompany:
    def __init__(self,product_id,product_name,purchase_price,selling_price,quantity):
        self.product_id = product_id
        self.product_name = product_name
        self.purchase_price = purchase_price
        self.selling_price = selling_price
        self.quantity = quantity

    def display_details(self):
        print("Product ID:",self.product_id)
        print("Product Name:",self.product_name)
        print("Purchase_price:",self.purchase_price)
        print("Selling_price:",self.selling_price)
        print("Available stock:",self.quantity)

    def calculate_profit(self,sold_quantity):
        if sold_quantity <= self.quantity:
            self.profit = (self.selling_price - self.purchase_price) * sold_quantity
            self.quantity -= sold_quantity

            print("Total sales:",self.selling_price * sold_quantity)
            print("Total Profit:",self.profit)
            print("Remaining Stock:",self.quantity)
        else:
            print("Insufficient Stock")

class Electronics(TradingCompany):

    def warranty(self):
        print("Warranty : 1 year")


class Clothing(TradingCompany):

    def size_deatils(self):
        print("Available sizes: S, M, L, XL")

class Furniture(TradingCompany):
    def delivery_details(self):
        print("Free Home Delivery Available")

e1 = Electronics(101,"Laptop",40000,50000,20)
c1 = Clothing(201,"Shirt",500,900,40)
f1 = Furniture(301,"Table",5000,6000,25)

print("--- Electronics---")
e1.display_details()
e1.warranty()
e1.calculate_profit(5)

print("---Clothing---")
c1.display_details()
c1.size_deatils()
c1.calculate_profit(10)

print("--- Furniture---")
f1.display_details()
f1.delivery_details()
f1.calculate_profit(2)


## OOps concept ###


class Employee:
    pass

class Employee:
    pass

emp1 = Employee()
emp2 = Employee()
emp3 = Employee()

# Instance   
class Employee:
    def __init__(self,emp_id,name,department,salary):
        self.emp_id = emp_id
        self.name = name
        self.department = department
        self.salary = salary

emp1 = Employee(201,"Amit","IT",50000)
emp2 = Employee(202,"Rohit","Finance",60000)
emp3 = Employee(203,"Sherya","HR",40000)

print(emp1.name)
print(emp1.department)

print(emp2.name)
print(emp2.department)

print(emp3.name)
print(emp3.department)

# class

class Employee:
    company = "TCS"
    location = "India"

    def __init__(self,name,department,salary):
        self.name = name
        self.department = department
        self.salary = salary

emp1 = Employee("Shivam","IT",50000)
emp2 = Employee("Arpit","Finance",40000)
emp3 = Employee("Priya","IT",40000)
emp4 = Employee("Sherya","HR",50000)

print(emp1.company)
print(emp2.company)
print(emp3.company)
print(emp4.company)

## Complete Real-World Company Example class and objects

class Employee:
    company = "Tops"

    def __init__(self,emp_id,name,department,salary):
        self.emp_id = emp_id
        self.name = name
        self.department = department
        self.salary = salary

    def display_details(self):

        print("Company:",self.company)
        print("Empployee ID:",self.emp_id)
        print("Name:",self.name)
        print("Department:",self.department)
        print("Salary",self.salary)

emp1 = Employee(301,"Rohit","IT",60000)
emp2 = Employee(302,"Amit","Finance",50000)
emp3 = Employee(303,"Priya","HR",55000)
emp4 = Employee(304,"Sherya","IT",45000)
emp5 = Employee(305,"Aryan","Marketing",40000)
emp6 = Employee(306,"Abhi","Accountant",30000)

emp1.display_details()
print("---------")

emp2.display_details()
print("---------")

emp3.display_details()
print("----------")

emp4.display_details()
print("--------")

emp5.display_details()
print("--------")

emp6.display_details()
print("--------")

### Constructor (__init__().

class Employee:
    def __init__(self):
        print("Employee obeject created")

emp1 = Employee()
emp2 = Employee()


# 1. Without __init__() Method

class Employee:
    def display(self):
        print("Employee ID:",self.emp_id)
        print("Name:",self.name)
        print("department:",self.department)
        print("Salary:",self.salary)

emp1 = Employee()

emp1.emp_id = 101
emp1.name = "Amit"
emp1.department = "IT"
emp1.salary = 50000

emp1.display()

emp2 = Employee()
emp2.emp_id = 201
emp2.name = "Shivam"
emp2.department = "Finane"
emp2.salary = 40000

emp2.display()

## using with __init__.


class Employee:
    def __init__(self,emp_id,name,department,salary):
        self.emp_id = emp_id
        self.name = name
        self.department = department
        self.salary = salary

    def display_details(self):
        print("Employee ID:",self.emp_id)
        print("Name:",self.name)
        print("Department:",self.department)
        print("Salary;",self.salary)

emp1 = Employee(301,"Shivam","IT",40000)
emp2 = Employee(302,"Ashish","Finance",45000)
emp3 = Employee(303,"Sherya","HR",35000)
emp4 = Employee(304,"Priya","IT",60000)

emp1.display_details()

print("--------------")

emp2.display_details()

print("-----------")

emp3.display_details()

print("----------")

emp4.display_details()

print("---------")


# self keyword()

class Employee:
    def __init__(self,name,department,salary):
        self.name = name
        self.salary = salary
        self.department = department
    def display_details(self):
        print("Name:",self.name)
        print("Salary:",self.salary)
        print("Department:",self.department)
    

emp1 = Employee("Shivam",50000,"IT")
emp2 = Employee("Abhi",40000,"Finance")

emp1.display_details()
emp2.display_details()

## Methods ###

# 1. Instance Method

class Employee:
    def __init__(self,name,salary):
        self.name = name
        self.salary = salary
    def display_details(self):
        print("Name:",self.name)
        print("Salary:",self.salary)

emp1 = Employee("Amit",50000)

emp1.display_details()

# Advanced instance method: Update salary

class Employee:
    def  __init__(self, name,salary):
        self.name = name
        self.salary = salary

    def increase_salary(self,amount):
        self.salary = self.salary + amount
    def display(self):
        print(self.name,self.salary)

emp1 = Employee("Aryan",40000)
emp1.increase_salary(10000)

emp1.display()

## class method


class Employee:
    company = "TCS"
    def __init__(self,name,):
            self.name = name
    @classmethod
    def change_company(cls,new_name):
        cls.company = new_name

emp1 = Employee("Shivam")
emp2 = Employee("Amit")

print(emp1.company)
print(emp1.company)

Employee.change_company("Infosys")

print(emp1.company)
print(emp1.company)

### Static Method

class Tradingcompany:

    @staticmethod
    def calculate_gst(price):
        gst = price *18/100
        return gst

result = Tradingcompany.calculate_gst(10000)
print("gst:",result)


## Advanced Concept: Method with Return

class  TradingCompany:
    def __init__(self,product,purchase_price,selling_price):
        self.product = product
        self.purchase_price = purchase_price
        self.selling_price = selling_price

    def calculate_profit(self):
        profit = self.selling_price - self.purchase_price
        return profit

Product1 = TradingCompany("Laptop",40000,50000)
result = Product1.calculate_profit()

print("Profit:",result)

## Real-World Project: Trading Company Management System

## Business scenario: A trading company purchases products and sells them to customers. The system manages stock, selling prices, profit and GST.


class TradingCompany:

      company_name = "ANAYA TRADING COMPANY"
      gst_rate = 18

      def __init__(self,product_id,product_name,purchase_price,selling_price,quantity):
          self.product_id = product_id
          self.product_name = product_name
          self.purchase_price = purchase_price
          self.selling_price = selling_price
          self.quantity = quantity

      def display_details(self):
          print("Company:",self.company_name)
          print("Product ID:",self.product_id)
          print("Product :",self.product_name)
          print("Purchase Price:",self.purchase_price)
          print("Selling Price:",self.selling_price)
          print("Stock:",self.quantity)

      def calculate_profit(self):
          profit = self.selling_price - self.purchase_price
          return profit

      def update_stock(self,sold_quantity):
        if sold_quantity <= self.quantity:
            self.quantity -= sold_quantity
            print("Stock Updated:",self.quantity)
        else:
            print("Insufficient Stock")

      @classmethod
      def change_gst(cls,new_rate):
        cls.gst_rate = new_rate
    
      @staticmethod
      def calculate_gst(price):
        return price*TradingCompany.gst_rate/100

Product1 = TradingCompany(101,"Laptop",40000,50000,20)
Product2 = TradingCompany(102,"Mobile",15000,20000,20)

Product1.display_details()
print("Profit:",Product1.calculate_profit())

Product1.update_stock(5)
print("GSt:",TradingCompany.calculate_gst(50000))

TradingCompany.change_gst(12)
print("Updated GST:",TradingCompany.calculate_gst(50000))


## 1. Employee Management System

class Employee:
    def __init__(self,emp_id,name,department,salary):
        self.emp_id = emp_id
        self.name = name
        self.department =department
        self.salary = salary

    def display_details(self):
        print("Employee ID:",self.emp_id)
        print("Name:",self.name)
        print("Department:",self.department)
        print("Salary:",self.salary)

    def calculate_bonus(self):
        bonus = self.salary * 10 / 100
        print("Annual Bonus:",bonus)

class Developer(Employee):

    def __init__(self, emp_id, name, department, salary,language):
        super().__init__(emp_id, name, department, salary)
        self.language = language  
    
    def developer_details(self):
        self.display_details()
        print("Programmin Language:",self.language)
        self.calculate_bonus()

class Manager(Employee):

    def __init__(self, emp_id, name, department, salary,team_size):
        super().__init__(emp_id, name, department, salary)
        self.team_size = team_size

    def manager_details(self):
        self.display_details()
        print("Team Size:",self.team_size)
        self.calculate_bonus()

class DataAnalyst(Employee):
    def __init__(self, emp_id, name, department, salary,tool):
        super().__init__(emp_id, name, department, salary)
        self.tool = tool
    
    def analyst_details(self):
        self.display_details()
        print("Analysis Tool:",self.tool)
        self.calculate_bonus()

d1 = Developer(101,"Amit","IT",50000,"Python")
m1 = Manager(201,"Sherya","HR",70000,"8")
a1 = DataAnalyst(301,"Shivam","Analytics",60000,"Power BI")

print("-----Developer Details--------")
d1.developer_details()

print("\n-----Manager Details---------")
m1.manager_details()

print("\n-------DataAnalyst Details-----")
a1.analyst_details()






        

















































