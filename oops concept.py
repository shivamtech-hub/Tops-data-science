
# ## What is OOPs in Python?
# # OOPs stands for Object-Oriented Programming. It is a programming approach in which we write code using Classes and Objects.

# # Class :- A class is a blueprint or template used to create objects.
# # Class ek design ya blueprint hoti hai jiske through hum objects create karte hain.
# class Employee:
#     emp_id = 101
#     name = "Shivam"
#     department = "IT"
#     salary = 50000

# print(Employee.name)
# print(Employee.salary)


# ## Object:- An object is an instance of a class.
# ## Class ke blueprint se jo actual entity create hoti hai use object kehte hain.

# class Employee:
#     emp_id = 201
#     name = "Shivam"
#     department = "IT"
#     salary = 60000

# emp1 = Employee()
# emp2 = Employee()

# print(emp1.name)
# print(emp2.salary)



# ## Attributes :- Attributes are variables that store information about an object or class.
# # There are two main types: 
# # A. Instance Attributes:- Instance attributes are variables that belong to individual objects. Each object can have different value.   

# class Employee:
#     def __init__(self,name,department,salary):
#         self.name = name
#         self.department = department
#         self.salary = salary

# emp1 = Employee("Amit","Marketing",90000)
# emp2 = Employee("Bhuvi","Data Science",80000)

# print(emp1.name,emp1.department,emp1.salary)
# print(emp2.name,emp2.department,emp2.salary)


# # B. Class Attributes:- Class attributes are variables shared by all objects of a class unless overridden.

# class Employee:
#     companny = "TCS"

#     def __init__(self,name,department,salary):
#         self.name = name
#         self.department = department
#         self.salary = salary

# emp1 = Employee("Shubham","Sales",50000)
# emp2 = Employee("Akash","HR",40000)

# print(emp1.companny)
# print(emp2.companny)


# ## Constructor – __init__() :- A constructor is a special method that is automatically called when an object is created.
# # Jab bhi hum class ka object banate hain, __init__() automatically execute hota hai.

# class Employee:
#     def __init__(self,emp_id,name,department,salary):
#         self.emp_id = emp_id
#         self.name = name
#         self.department = department
#         self.salary = salary


# emp1 = Employee(101,"Shivam","IT",50000)
# emp2 = Employee(102,"Rohit","HR",60000)

# print(emp1.emp_id,emp1.name,emp1.department,emp1.salary)
# print(emp2.emp_id,emp2.name,emp2.department,emp2.salary)


# ##  Self Keyword :- self represents the current object of a class.
# # Self batata hai ki current object ka data access ya modify karna hai.

# class Employee:
#     def __init__(self,name,salary,department):
#         self.name = name
#         self.salary = salary
#         self.department = department

#     def display(self):
#         print(self.name)
#         print(self.salary)
#         print(self.department)

# emp1 = Employee("Shivam",50000,"Finance")

# emp1.display()

# ## Methods in Python :- A method is a function defined inside a class.
# # There are three important types of methods.

# # A. Instance Method :- Works with individual object data and uses self.

# class Employee:
#     def __init__(self,name,department,salary):
#         self.name = name
#         self.department = department
#         self.salary = salary

#     def display(self):
#         print(self.name,self.department,self.salary)

# emp1 = Employee("Surbhi","IT",40000)
# emp1.display()

# # B. Class Method :- Works with class-level data and uses cls.

# class Employee:
#     company = "Tcs"

#     @classmethod
#     def change_company(cls,new_name):
#         cls.company = new_name

# Employee.change_company("Infosys")

# print(Employee.company)

# # C. Static Method :- A static method does not require self or cls. It is used for utility operations related to the class.

# class Employee:

#     @staticmethod
#     def calculate_bonus(salary):
#         return salary * 0.10
# print(Employee.calculate_bonus(50000))

# ### Inheritance

# class Employee:
#     def __init__(self,emp_id,name,salary):
#         self.emp_id = emp_id
#         self.name = name
#         self.salary = salary

# ### __init__:- __init__() is a special method in Python that automatically runs when we create an object of a class.It initializes object attributes.
 

# class Employee:
#     def __init__(self,emp_id,name,department,salary):
#         self.emp_id = emp_id
#         self.name = name
#         self.department = department
#         self.salary = salary

#     def display_details(self):
#         print("Employee ID:",self.emp_id)
#         print("Name;",self.name)
#         print("Department:",self.department)
#         print("Salary:",self.salary)

# emp1 = Employee(401,"Ansh","IT",50000)
# emp2 = Employee(402,"Aryan","HR",40000)

# emp1.display_details()
# emp2.display_details()

# ## without __init__:- 

# class Employee:
#     pass
# emp1 = Employee()

# emp1.emp_id = 101
# emp1.name = "Amit"
# emp1.salary = 40000

# print(emp1.emp_id,emp1.name,emp1.salary)

# ###### with __init__:- 

# class Employee:
#     def __init__(self,emp_id,name,salary):
#         self.emp_id = emp_id
#         self.name = name
#         self.salary = salary

# emp1 = Employee(101,"Vivek",45000)

# print(emp1.emp_id,emp1.name,emp1.salary)


# ## self:- self is a reference to the current object of a class. It is used to access the attributes and methods of that particular object.

# class Employee:
#     def __init__(self,emp_id,name,department,salary):
#         self.emp_id = emp_id
#         self.name = name
#         self.department = department
#         self.salary = salary

#     def display_details(self):
#         print("Employee ID:",self.emp_id)
#         print("Name:",self.name)
#         print("Department:",self.department)
#         print("Salary:",self.salary)

# emp1 = Employee(101,"Vikash","IT",45000)
# emp2 = Employee(102,"Ajay","Sales",30000)
# emp3 = Employee(103,"Sakshi","Finance",50000)

# emp1.display_details()
# emp2.display_details()
# emp3.display_details()


# ## __init__

# class Employee:
#     def __init__(self,name,department,salary):
#         self.name = name
#         self.department = department
#         self.salary = salary

#         print("Employee Objects initialized")

#     def display(self):
#         print(self.name,self.department,self.salary)

# emp1 = Employee("Ronak","IT",45000)
# emp2 = Employee("Aryan","HR",50000)

# emp1.display()
# emp2.display()


# ## Inheritance:- Inheritance is an OOP concept in which one class acquires the properties and methods of another class.

# # single Inheritance

# ## Project 1: E-commerce Shopping System

# class Product:
#     def __init__(self,product_id,name,price):
#         self.product_id = product_id
#         self.name = name
#         self.price = price

#     def display(self):
#         print(self.product_id,self.name,self.price)

# class Electronic(Product):
#     def __init__(self, product_id, name, price,warranty):
#         super().__init__(product_id, name, price)
#         self.warranty = warranty

#     def show_details(self):
#         self.display()
#         print("Warranty:",self.warranty)

# p1 = Electronic(101,"Mobile",15000,"2 Years")

# p1.show_details()

# ## Multiple Inheritance

# ## Project 2: Banking Management System


# class Account:
#     def account_details(self):
#         print("Account Holder:,Amit")
#         print("Account Number:,45686")
#         print("Balance:,50000")

# class Transaction:
#     def deposit(self,amount):
#         print("Deposited:",amount)

#     def withdraw(self,amount):
#         print("Withdrawn:",amount)

# class BankingSystem(Account,Transaction):

#     def customer_details(self):
#         print("Banking System Active")

# customer = BankingSystem()

# customer.account_details()
# customer.deposit(5000)
# customer.withdraw(2000)
# customer.customer_details()

# ## Multilevel Inheritance

# ## Project 3: Vehicle Rental Management System

# class Vehicle:
#     def vehicle_info(self):
#         print("Vehicle: Available")

# class Car(Vehicle):
#     def car_info(self):
#         print("Car:Available")
#         print("Seats:5")

# class RentalCar(Car):
#     def rental_details(self):
#         print("Rent Per Day: 2000")

# booking = RentalCar()

# booking.vehicle_info()
# booking.car_info()
# booking.rental_details()


# ## Hierarchical Inheritance

# ## Project 4: Hospital Management System

# class Hospital():
#     def hospital_details(self):
#         print("Hospital: City Care Hospital")

# class Doctor(Hospital):
#     def docter_work(self):
#         print("Doctor: Treating Patients")

# class Nurse(Hospital):
#     def nurse_work(self):
#         print("Nurse: Patients Care")

# class Pharmacist(Hospital):
#     def medicine_work(self):
#         print("Pharamacist: Managing Medicines")

# d = Doctor()
# n = Nurse()
# p = Pharmacist() 

# d.hospital_details()
# d.docter_work()

# n.hospital_details()
# n.nurse_work()

# p.hospital_details()
# p.medicine_work()


# ## Hybrid Inheritance

# ## Project 5: Online Payment Management System


# class Payment:
#     def payment_status(self):
#         print("Payment System Active")

# class UPI(Payment):
#     def upi_payment(self):
#         print("UPI Payment:20000")


# class Card(Payment):
#     def car_Payment(self):

#         print("Card Payment: 33000")


# class OnlinePayment(UPI,Card):
#     def total_payment(self):
#         print("Online Payment Successful")

# p = OnlinePayment()

# p.payment_status()
# p.upi_payment()
# p.car_Payment()
# p.total_payment()


## Company Project: Trading Management System (Practical Task)

## single inheritance

class stock:
    def __init__(self,stock_id,stock_name,current_price):
        self.stock_id = stock_id
        self.stock_name = stock_name
        self.current_price = current_price

class StockTrading(stock):
    def __init__(self, stock_id, stock_name, current_price,buy_stock):
        super().__init__(stock_id, stock_name, current_price)
        self.buy_stock = buy_stock

    def display_details(self):
        print("Stock ID:", self.stock_id)
        print("Stock Name:",self.stock_name)
        print("Price:",self.current_price)
        print("Buy Price:",self.buy_stock)

S1 = StockTrading(201,"TATA",3500,3400) 

S1.display_details()

## multiple inheritance

class Stock:
    def __init__(self,stock_id,stock_name,current_price):
        self.stock_id = stock_id
        self.stock_name = stock_name
        self.current_price = current_price

    def stock_details(self):
        print("Stock ID:",self.stock_id)
        print("Stock Name:",self.stock_name)
        print("Current Price:",self.current_price)

class Payment:
    def __init__(self,buy_stock,buy_price,payment):
        self.buy_stock = buy_stock
        self.buy_price = buy_price
        self.payment = payment

    def payment_details(self):
        print("Buy Stock:",self.buy_stock)
        print("Payment:",self.payment)
        print("Buy_price:",self.buy_price)


class TradingSystem(Stock,Payment):
    def __init__(self, stock_id, stock_name, current_price,buy_stock,payment,buy_price):
        super().__init__(stock_id, stock_name, current_price)
        Payment.__init__(self,buy_stock,payment,buy_price)

    def display_details(self):
        self.stock_details()
        self.payment_details()

t1 = TradingSystem(101,"Jio",1500,14,1400,1300)

print("------------")
t1.display_details()


## Multilevel Inheritance

# Trading Management Sustem

class Trading:
    def __init__(self,trading_id,trading_name,capital):
        self.trading_id = trading_id
        self.trading_name = trading_name
        self.capital = capital

    def trading_details(self):
        print("Trading ID:",self.trading_id)
        print("Trading Name:",self.trading_name)
        print("Capital:",self.capital)

class EquityTrading(Trading):
    def __init__(self, trading_id, trading_name, capital,stock_name,quantity):
        super().__init__(trading_id, trading_name, capital)
        self.stock_name = stock_name
        self.quantity = quantity

    def equity_details(self):
        print("Stock Name:",self.stock_name)
        print("Quantity:",self.quantity)

class IndradayTrading(EquityTrading):
    def __init__(self, trading_id, trading_name, capital, stock_name, quantity,buy_price,sell_price):
        super().__init__(trading_id, trading_name, capital, stock_name, quantity)
        self.buy_price = buy_price
        self.sell_price = sell_price

    def calculate_profit(self):
        profit = (self.sell_price - self.buy_price) * self.quantity
        print("Total Profit/Loss:",profit)

t1 = IndradayTrading(101,"Intraday Trading",500000,"TCS",10,3500,3600)

t1.trading_details()
t1.equity_details()
t1.calculate_profit()


## Hierarchical Inheritance
# 1. Equity Trading – Shares of companies like TCS, Reliance, Infosys.
# 2. Commodity Trading – Gold, Silver, Crude Oil.
# 3. Currency Trading – USD, EUR, GBP, INR.

class Trading:
    def __init__(self,trading_id,trading_name,capital):
        self.trading_id = trading_id
        self.trading_name = trading_name
        self.capital = capital

    def trading_details(self):
        print("Trading ID:",self.trading_id)
        print("Trading Name:",self.trading_name)
        print("Capital:",self.capital)

class Equity(Trading):
    def __init__(self, trading_id, trading_name,capital,stock_name,shares):
        super().__init__(trading_id, trading_name,capital)
        self.stock_name = stock_name
        self.shares = shares

    def buy_shares(self):
        print("Stock Name:",self.stock_name)
        print("Total Shares:",self.shares)


class Commodity(Trading):
    def __init__(self, trading_id, trading_name, capital,commodity_name,quantity):
        super().__init__(trading_id, trading_name, capital)
        self.commodity_name = commodity_name
        self.quantity = quantity

    def buy_gold(self):
        print("Commodity:",self.commodity_name)
        print("Quantity:",self.quantity,"Grams")

class Currency(Trading):
    def __init__(self, trading_id, trading_name, capital,currency_name,amount):
        super().__init__(trading_id, trading_name, capital)
        self.currency_name = currency_name
        self.amount = amount

    def exchange(self):
        print("Currency:",self.currency_name)
        print("Amount:",self.amount)

e1 = Equity(101,"Equity Trading",500000,"TCS",50)
c1 = Commodity(102,"Commodity Trading",300000,"Gold",100)
f1 = Currency(103,"Currency Trading",200000,"USD",500)

print("\n------EQUITY TRADING-----")

e1.trading_details()
e1.buy_shares()

print("\n----------COMMODITY TRADING---------")
c1.trading_details()
c1.buy_gold()

print("\n--------CURRENCY TRADING------")
f1.trading_details()
f1.exchange()


### Task 5 – Hybrid Inheritance

class Trading:
    def __init__(self,trading_id,trading_name,capital):
        self.trading_id = trading_id
        self.trading_name = trading_name
        self.capital = capital

    def trading_details(self):
        print("Trading ID:",self.trading_id)
        print("Trading Name:",self.trading_name)
        print("Capital:",self.capital)

class EquityTrading(Trading):
    def __init__(self, trading_id, trading_name, capital,stock_name,quantity,buy_price,sell_price,payment):
        super().__init__(trading_id, trading_name, capital)
        self.stock_name = stock_name
        self.quantity = quantity
        self.buy_price = buy_price
        self.sell_price = sell_price
        self.payment = payment

    def equity_details(self):
        print("Stock Name:", self.Stock_name)
        print("Quantity:",self.quantity)

class Payment:
    def __init__(self,payment_method, **kwargs):
        super().__init__(**kwargs)
        self.payment_method = payment_method

    def payment_details(self):
        print("Payment Mathod:",self.payment_method)

class IntradayTrading(EquityTrading,Payment):
    def __init__(self, **kwargs):
        super().__init__(**kwargs)

    def calculate_profit(self):
        profit = (self.sell_price - self.buy_price) * self.quantity
        print("Profit/Loss:",profit)

    class TradingSystem(IndradayTrading):
        def trading_report(self):
            self.trading_details()
            self.equity_details()
            self.payment_details()
            self.calculate_profit()

t1 = TradingSystem(trading_id=101,
                   trading_name = "Intraday Trading",
                   capital = 500000,
                   stock_name = "TCS",
                   quantity = 10,
                   buy_price = 3500,
                   sell_price = 3600,
                   payment_method = "UPI")

t1.trading_report() 







    








































