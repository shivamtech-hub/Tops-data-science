
# class TradingCompany:

#       company_name = "ANAYA TRADING COMPANY"
#       gst_rate = 18

#       def __init__(self,product_id,product_name,purchase_price,selling_price,quantity):
#            self.product_id = product_id
#            self.product_name = product_name
#            self.purchase_price = purchase_price
#            self.selling_price = selling_price
#            self.quantity = quantity

#       def display_details(self):
#            print("Company:",self.company_name)
#            print("Product ID:",self.product_id)
#            print("Product :",self.product_name)
#            print("Purchase Price:",self.purchase_price)
#            print("Selling Price:",self.selling_price)
#            print("Stock:",self.quantity)

#       def calculate_profit(self):
#           profit = self.selling_price - self.purchase_price
#           return profit

#       def update_stock(self,sold_quantity):
#         if sold_quantity <= self.quantity:
#             self.quantity -= sold_quantity
#             print("Stock Updated:",self.quantity)
#         else:
#             print("Insufficient Stock")

#       @classmethod
#       def change_gst(cls,new_rate):
#         cls.gst_rate = new_rate
    
#       @staticmethod
#       def calculate_gst(price):
#         return price*TradingCompany.gst_rate/100

# Product1 = TradingCompany(101,"Laptop",40000,50000,20)
# Product2 = TradingCompany(102,"Mobile",15000,20000,20)

# Product1.display_details()
# print("Profit:",Product1.calculate_profit())

# Product1.update_stock(5)
# print("GSt:",TradingCompany.calculate_gst(50000))

# TradingCompany.change_gst(12)
# print("Updated GST:",TradingCompany.calculate_gst(50000))

# ## 2. Project 1 – E-commerce Company Employee Task

# # Business Problem: XYZ Company ke Sales Manager ko employees ki salary aur performance ki report chahiye.

# employee = [{"id":101,"name":"Rahul","department":"IT","salary":50000,"sales":80000},
#            {"id":102,"name":"Amit","department":"Sales","salary":40000,"sales":120000},
#            {"id": 103, "name": "Priya", "department": "HR", "salary": 40000, "sales": 30000},
#            {"id": 104, "name": "Neha", "department": "Sales", "salary": 45000, "sales": 150000},
#            {"id": 105, "name": "Ravi", "department": "IT", "salary": 55000, "sales": 90000}]

# # Question: Manager wants to see all employee records.

# for emp in employee:
#     print(emp)

# # Task 2. Find employees whose salary is greater than 40,000

# for emp in employee:
#     if emp["salary"]>40000:
#         print(emp["name"],emp["salary"])

# # Task 3. Calculate total company salary expense

# total_salary = 0
# for emp in employee:
#     total_salary = total_salary + emp["salary"]

# print("total_salary:",total_salary)

# # Task 4. Find highest sales employee

# highest_sales = 0
# top_employee = ""

# for emp in employee:
#     if emp["sales"]> highest_sales:
#         highest_sales = emp["sales"]
#         top_employee = emp["name"]

# print("Top Employee:",top_employee)
# print("Sales:",highest_sales)

# # Task 5. Calculate average employee salary

# total_salary = 0
# for emp in employee:
#     total_salary += emp["salary"]
# average_salary = total_salary/len(employee)

# print("Average Salary:",average_salary)


# ## 3. Project 2 – Retail Company Sales Analysis

# sales = [{"product":"Laptop","price":50000,"quantity":5},
#          {"product":"Mobile","price":45000,"quantity":10},
#          {"product":"Keyboard","price":35000,"quantity":40},
#          {"product":"Mouse","price":12000,"quantity":45},
#          {"product":"Moniter","price":15000,"quantity":2},
#          {"product":"Tablet","price":75000,"quantity":3},
#          {"product":"Calculator","price":3000,"quantity":4},
#          {"product":"Printer","price":450000,"quantity":25}]


# # Task 6. Calculate revenue of every product

# for item in sales:
#     revenue = item["price"] * item["quantity"]

#     print(item["product"],revenue)

# # Task 7. Calculate total revenue

# total_revenue = 0

# for item in sales:
#     revenue = item["price"] * item["quantity"]
#     total_revenue += revenue

# print("Total Revenue:",total_revenue)


# # Task 8. Find the product generating maximum revenue

# max_revenue = 0
# best_product = "" 

# for item in sales:
#     revenue = item["price"] * item["quantity"]
#     if revenue > max_revenue:
#         max_revenue = revenue
#         best_product = item["quantity"]
# print("Best_Product:",best_product)
# print("Revenue:",max_revenue)

# # Task 9. Find products with quantity greater than 10

# for item in sales:
#     if item["quantity"] > 10:
#         print(item["product"])
#         print(item["quantity"])


# ### 4. Project 3 – Customer Data Cleaning

# # Business problem: Company ke customer records mein missing names, duplicate customer IDs aur incorrect data aa raha hai.


# customers = [
#     {"id": 1, "name": "Rahul", "city": "Surat"},
#     {"id": 2, "name": "Amit", "city": "Mumbai"},
#     {"id": 3, "name": None, "city": "Delhi"},
#     {"id": 4, "name": "Priya", "city": None},
#     {"id": 2, "name": "Amit", "city": "Mumbai"}]

# # Task 10. Find missing customer information

# for customer in customers:
#     if customer["name"] is None or customer["city"] is None:
#         print(customer)


# # Task 11. Remove duplicate customer records

# unique_customer = []

# for customer in customers:
#     if customer in customers:
#         unique_customer.append(customer)
# print(unique_customer)


# # Task 12. Replace missing customer names with Unknown

# for customer in customers:
#     if customer["name"] is None:
#         customer["name"] = "Unknown"

# print(customers)


# ### 5. Project 4 – Python Functions for Business Automation

# # Task 13. Create a function to calculate employee bonus

# def calculate_bonus(sales):
#     if sales > 100000:
#         bonus = sales *0.10
#     elif sales > 50000:
#         bonus = sales * 0.05
#     else:
#         bonus = 0
#         return bonus

# print(calculate_bonus(120000))
# print(calculate_bonus(80000))
# print(calculate_bonus(30000))

# ## Task 14. Create a function to calculate profit

# def calculate_profit(cost_price,selling_price,quantity):
#     profit = (selling_price - cost_price) * quantity
#     return profit
# result  = calculate_profit(400,600,50)

# print("Total Profit:",result)



# ######## 10-12-2026 #########

# ## class

# class Employee:
#     pass

# # Object

# class Employee:
#     pass

# emp1 = Employee()
# emp2 = Employee()
# emp3 = Employee()

# ## __init__ contractor

# class Employee:
#     def __init__(self,emp_id,name,department,salary):
#         self.emp_id = emp_id
#         self.name = name
#         self.department = department
#         self.salary = salary

# emp1 = Employee(201,"Amit","IT",50000)
# emp2 = Employee(202,"Aryan","HR",45000)
# emp3 = Employee(203,"Sherya","Finance",60000)

# print(emp1.emp_id,emp1.name,emp1.department,emp1.salary)
# print(emp2.emp_id,emp2.name,emp2.department,emp2.salary)
# print(emp3.emp_id,emp3.name,emp3.department,emp3.salary)

# # self

# class Employee:
#     def __init__(self,emp_id,name,department,salary):
#         self.emp_id = emp_id
#         self.name = name
#         self.department = department
#         self.salary = salary
# emp1 = Employee(301,"Shivam","IT",45000)
# emp2 = Employee(302,"Rohit","Finance",60000)
# emp3 = Employee(303,"Virat","Marketing",65000)

# print(emp1.emp_id)
# print(emp1.name)
# print(emp1.department)
# print(emp1.salary)
# print(emp2.emp_id,emp2.name,emp2.department,emp2.salary)
# print(emp3.emp_id,emp3.name,emp3.department,emp3.salary)


# # display

# class Employee:
#     def __init__(self,name,department,salary):
#         self.name = name
#         self.department = department
#         self.salary = salary
#     def display(self):
#         print("Employee ID:",self.name)
#         print("Employee Name:",self.name)
#         print("Employee Department:",self.department)
#         print("Employee Salary:",self.salary)

# emp1 = Employee("Shivam","IT",50000)
# emp2 = Employee("Amit","HR",45000)

# emp1.display()
# emp2.display()

# super()

# class Employee:
#     def __init__(self,name,department,salary):
#         self.name = name
#         self.department = department
#         self.salary = salary

#     def display(self):
#         print("Employee Name:",self.name)
#         print("Employee Department:",self.department)
#         print("Employee Salary:",self.salary)

# class PermanentEmplouyee(Employee):
#     def __init__(self, name, department, salary):
#         super().__init__(name, department, salary)

#         elf.bonus = bonus

#     def display(self):

#         super().display()

#         print("Bonus:", self.bonus)


# class ContractEmployee(Employee):

#     def __init__(self, name, salary, contract_months):

#         super().__init__(name, salary)

#         self.contract_months = contract_months

#     def display(self):

#         super().display()

#         print("Contract Months:", self.contract_months)

# emp1 = PermanentEmployee("Shivam", 50000, 10000)

# emp2 = ContractEmployee("Amit", 40000, 12)


# emp1.display()

# print("----------------")

# emp2.display()



#### 11-12-2026 ####

class Employee:
    def __init__(self,name,degree,address):
        self.name = name
        self.degree = degree
        self.address = address

    def display_details(self):
        print("Employee Name:",self.name)
        print("Degree:",self.degree)
        print("Address:",self.name)

emp1 = Employee("Amit","Btech","Surat")

emp1.display_details()


# class ID(Employee):
#     def __init__(self,emp_id,name,degree,address):
#         self.Employeeid  = emp_id


## Multiple inheritance:- 

## parent class1

class father:
    def __init__(self,name,surname):
        self.name = name
        self.surname = surname

# parent class2

class mother:
    def __init__(self,m_name,age):
        self.m_name = m_name
        self.age = age

class child(father,mother):
    def __init__(self, name, surname,m_name,age,child_name):
        father.__init__(self,name,surname)
        mother.__init__(self,m_name,age)
        self.child_name = child_name

    def display_details(self):
        print("Name:",self.name)
        print("Surname:",self.surname)
        print("Mother:",self.m_name)
        print("Age:",self.age)
        print("Child:",self.child_name)

c1 = child("Aryan","aaa","abc",45,"Ansh")

c1.display_details()

### 

class Employee:
    def employee_details(self):
        print("Employee Name: Shivam")
        print("Employee ID: 201")


        
class Sales:
    def sales_details(self):
        print("Total sales: 500000")
        print("sales target: 700000")

class SalesManager(Employee,Sales):
    def manager_details(self):
        print("Position: Sales Manager")

m1 = SalesManager()

m1.employee_details()
m1.sales_details()
m1.manager_details()



## Multilevel Inheritance:-Multilevel Inheritance is a type of inheritance in Python in which one class inherits from another class, 
# and a third class inherits from the second class.

class grandfather:
    def __init__(self,grandfathername):
        self.grandfathername = grandfathername

class father(grandfather):
    def __init__(self, grandfathername,fathername):
        super().__init__(grandfathername)
        self.fathername = fathername

class child(father):
    def __init__(self, grandfathername, fathername,childname):
        super().__init__(grandfathername, fathername)
        self.childname = childname

    def display_details(self):
        print("grandfahtername:",self.grandfathername)
        print("fathername:",self.fathername)
        print("childname:",self.childname)

c1 = child("Amit","Aryan","Divyansh")

c1.display_details()


### 14-12-26
# Task
# vehicle Management System



class Vehicle:
     def __init__(self,brand,model,year):
         self.brand = brand
         self.model = model
         self.year = year

     def display_vehicle   (self):
         print("Brand:",self.brand)
         print("Model:",self.model)
         print("Year:",self.year)

class Car(Vehicle):
     def __init__(self, brand, model, year,fuel_type):
         super().__init__(brand, model, year)
         self.fuel_type = fuel_type

     def display_car(self):
         self.display_vehicle()
         print("Fuel Type:",self.fuel_type)

class Bike(Vehicle):
     def __init__(self, brand, model, year,engine_cc):
         super().__init__(brand, model, year)
         self.engine_cc = engine_cc

     def display_bike(self):
         self.display_vehicle()
         print("Engine CC:",self.engine_cc)
v1 = Vehicle("Tata","SUV350",2021)
car = Car("Toyata","ASDX",2025,"Diesel")
bike1 = Bike("Royal Enfield","Classic 350",2024,350)


print("-----Vehicle Details----")
v1.display_vehicle()

print("----- CAR DETAILS -----")
car.display_car()

print("\n----- BIKE DETAILS -----")
bike1.display_bike()



## Task 5 – Employee Salary Management

class Employee:
    def __init__(self,emp_id,name,salary):
        self.emp_id = emp_id
        self.name = name
        self.salary = salary

    def display_details(self):
        print("Employee ID:",self.emp_id)
        print("Name:",self.name)
        print("Salary:",self.salary)

class Developer(Employee):
    def __init__(self, emp_id, name, salary,programming_language,bonus):
        super().__init__(emp_id, name, salary)
        self.programming_language = programming_language
        self.bonus = bonus

    def developer_details(self):
        self.display_details()
        print("Programming Language:",self.programming_language)
        print("Bonus:",self.bonus)

class Manager(Employee):
    def __init__(self, emp_id, name, salary,department,bonus):
        super().__init__(emp_id, name, salary)
        self.department = department
        self.bonus = bonus

    def manager_details(self):
        self.display_details()
        print("Department:",self.department)
        print("Bonus:",self.bonus)

e1 = Employee(101,"Amit",45000)


d1 = Developer(102,"sherya",60000,"Java",5000)
m1 = Manager(103,"Anvi",40000,"HR",4000)

print("------Employee---------")
e1.display_details()

print("---------Developer Details------")
d1.developer_details()

print("Manger details----------")
m1.manager_details()


### 16-12-2026#####

## Encapsulation :- Encapsulation means combining data and methods inside a class and controlling access to internal data.
# Encapsulation is an OOP concept in Python that combines data (variables) and methods (functions) into a single class
#  and restricts direct access to some data to protect it from unauthorized modification.
## Encapsulation ka matlab hai data aur methods ko ek class ke andar combine karna aur data ko controlled access dena.

class Customer:
    def __init__(self,name):
        self._name = name
   
    def display(self):
        print("Customer Name:",self._name)
    
    
c1 = Customer("Amitabh")
c1.display()

print(c1._name)

# types of Encapsulation
# Public
# Protected
# Private

# Public :- Accessible from inside and outside the class.
# 1. Public: Sabhi access kar sakte hain.
class Customer:
    def __init__(self,name):
        self.name = name
c1 = Customer("Amit")
print(c1.name)


# # Protected :- A single underscore _ indicates that an attribute is intended for internal use and should be accessed carefully.
# 2. Protected: Class aur child class ke liye intended hai.
class Customer:
    def __init__(self,name):
        self._name = name
c1 = Customer("Tanvi")
print(c1._name)

## Private :- A double underscore __ triggers name mangling, making direct access through the original attribute name unavailable. 
# 3. Private: Sirf apni class ke andar use karne ke liye intended hai.

class Customer:
     def __init__(self,name):
        self.__name = name
     def display(self):
         print("Customer Name:",self.__name)

c1 = Customer("Sharddha")
c1.display()
    
### Polymorphism:- one name many forms.
# the same method name can perform different actions depending on which objects calls it. real life example think about a person who has diffrent roles.
# At home :- acts as a parent
# At office :- acts as an employee
# In college :- acts as a student.

class FullTimeEmployee:
    def calculate_salary(self):
        print("Full time employee  receives fixed mothly salary")

class PartTimeEmployee:
    def calculate_salary(self):
        print("Part time employee receives salary according to working hours")

class InterTypeEmployee:
    def calculate_salary(self):
        print("Inter receives a fixed stipend ")

emp1 = FullTimeEmployee()
emp2 = PartTimeEmployee()
emp3 = InterTypeEmployee()

emp1.calculate_salary()
emp2.calculate_salary()
emp3.calculate_salary()

### Method Overriding :- 

class Employee:
    def __init__(self,name,salary):
        self.name = name
        self.salary = salary

    def work(self):
        print(self.name,"Employees performs general company work ",self.salary)

class DataAnalyst(Employee):
    def work(self):
        print(self.name, "analyzes data using SQL and Power BI",self.salary)

class PythonDeveloper(Employee):
    def work(self):
        print(self.name," develops applications using Python",self.salary)

class Trainer(Employee):
    def work(self):
        print(self.name," teaches python and Data Analytics",self.salary)

e1 = Employee("Rahul",45000)
e2 = DataAnalyst("Rahul",40000)
e3 = PythonDeveloper("Amit",45000)
e4 = Trainer("Priya",60000)

e1.work()
e2.work()
e3.work()
e4.work()

## Methods Overloading :-

class Employee:
    def __init__(self,name,salary):
        self.name = name
        self.salary = salary

    def work(self,technology=None, tool=None):
       
       if technology is None and tool is None:
         print(self.name,"performs general company work") 
    
       elif tool is None:
         print(self.name,"works with",technology)
       else:
           print(self.name,"works with",technology,"using",tool)

e1 = Employee("Amit",50000)

e1.work("Python")
e1.work("Python","VS code")

### Encapsulation – Real-World Example (Banking System)

class BankAccount:
    def __init__(self,name,balance):
        self.name = name
        self.__balance = balance
    def deposit(self,amount):
      if amount > 0:
          self.__balance += amount
          print("Deposit Successful:",amount)

    def withdrawn(self,amount):
     if 0 < amount <= self.__balance:
         self.__balance -= amount
         print("Withdrawn Successful:",amount)
     else:
         print("Insufficient Balance")
    
    def display(self):
        print("customer:",self.name)
        print("Account Balance:",self.__balance)

c1 = BankAccount("Amit",50000)

c1.deposit(10000)
c1.withdrawn(5000)
c1.display()

### Employee Mangement System

class Employee:
    def __init__(self,name):
        self.name = name

    def company_info(self):
        print("Name:",self.name)

class Developer(Employee):
    def __init__(self, name,salary):
        super().__init__(name)
        self.salary = salary
    def developer_details(self):
        self.company_info()
        print("Salary:",self.salary)

class Manager(Employee):
    def __init__(self, name,salary):
        super().__init__(name)
        self.salary = salary
    def manager_details(self):
        self.company_info()
        print("Salary:",self.salary)

c1 = Employee("ABC Technologies")
d1 = Developer("Amit",50000)
m1 = Manager("Priyansh",80000)

print("---------Company------------")
c1.company_info()

print("-------Developer----------")
d1.developer_details()

print("-------Manager---------")
m1.manager_details()


# class Employee:
#     def __init__(self,name):
#         self.name = name
#     def company_info(self):
#         print("Company name:,ABC Technologies")

#     @abstracmethod

# class Developer(Employee):
#     def calculate_salary(self,salary):
#             print(f"{self.name} salary:{salary}")

# class Manager(Employee):
#     def calculate_salary(self,salary):
#         print(f"{self.name}salary:{salary}")

# print("--------Company------")

# d1 = Developer("Amit")
# d1.company_info()
# d1.calculate_salary(50000)

# print("-------Manager----------")

# m1 = Manager("Aryan")
# m1.company_info()
# m1.calculate_salary(80000)

##### 2. Tuple – tuple :- A tuple is an ordered and immutable collection that stores multiple elements. It allows duplicate values.
# 1. List – A list is an ordered and mutable collection that stores multiple elements. It allows duplicate values and  different data types.
## (B) tuple :- Tuple stores multiple values. It is an ordered collection, but its elements cannot be changed after creation.
###   3. Set :– A set is an unordered and mutable collection of unique elements. It does not allow duplicate values.
##### 4. Dictionary – dict :- A dictionary is a mutable collection that stores data in key-value pairs. Keys must be unique.


employee = ["Amit","Ishan","Priya","Smiriti"]

print(employee.index("Amit"))
print(employee.index("Smiriti"))

number = (10,20,30,40,50,60)
print(number[1:2])

employees = ("Riyansh","Parag","Shivam")

print(employees[2:3])










    


















        







