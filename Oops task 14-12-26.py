##  Task 1 Student Management System

class Student:
    def __init__(self,name,roll_no,marks):
        self.name = name
        self.roll_no = roll_no
        self.marks = marks

    def display_details(self):
        if self.marks >=35:
           print(f"Name: {self.name} \n roll_no: {self.roll_no} \n marks: {self.marks} pass")
        else:
            print(f"Name: {self.name} \n roll_no: {self.roll_no} \n marks: {self.marks} fail")


s1 = Student("Amit",15,65)

s1.display_details()


## Task 2 Bank Management System

class Bank:
    def __init__(self, account_holder,account_no,balance):
        self.account_holder = account_holder
        self.account_no = account_no
        self.balance = balance

    def display_details(self):
        print("Account Holder:", self.account_holder)
        print("Account Number:",self.account_no)
        print("Balance:",self.balance)

    def deposit(self,amount):
        self.balance += amount
        print("Deposited Amount:",amount)

    def withdrawn(self,amount):
       if amount <= self.balance:
          self.balance -= amount
          print("Withdrawn Amount:",amount) 
       else:
          print("Insufficient Balance")

    def check_balance(self):
        print("Available Balance:",self.balance)

b1 = Bank("Aryan",455524,50000)
b2 = Bank("Shivam",146416,45000)


b1.display_details()
b1.deposit(5000)
b1.withdrawn(2000)
b1.check_balance()

b2.display_details()
b2.deposit(10000)
b2.withdrawn(120000)
b2.check_balance()


## Task 3 Employee Management System

class Employee:
    def __init__(self,emp_id,name,salary):
        self.emp_id = emp_id
        self.name = name
        self.salary = salary

    def display_details(self):
        print("Employee ID:",self.emp_id)
        print("Name;",self.name)
        print("Salary:",self.salary)

class Developer(Employee):
    def __init__(self, emp_id, name, salary,programming_language):
        super().__init__(emp_id, name, salary)
        self.programming_language = programming_language

    def developer_details(self):
        print("Programming Language:",self.programming_language)

class Manager(Employee):
    def __init__(self, emp_id, name, salary,department):
        super().__init__(emp_id, name, salary)
        self.department = department

    def display_manager(self):
        self.display_details()
        print("Department;",self.department)

e1 = Employee(201,"Sherya",45000)
d1 = Developer(101,"Amit",50000,"Java")
m1 = Manager(102,"Aryan",40000,"IT")

e1.display_details()
print("---------------")

d1.developer_details()

print("--------------")
m1.display_manager()

## Task 4 – Vehicle Management System
 
class Vehicle:
    def __init__(self,brand,model,year):
        self.brand = brand
        self.model = model
        self.year = year

    def display_details(self):
        print("Brand:",self.brand)
        print("Model:",self.model)
        print("Year:",self.year)

class Car(Vehicle):
    def __init__(self, brand, model, year,fuel_type):
        super().__init__(brand, model, year)
        self.fuel_type = fuel_type
    
    def car_details(self):
        self.display_details()
        print("Fuel Type:",self.fuel_type)

class Bike(Vehicle):
    def __init__(self, brand, model,year,engine_cc):
        super().__init__(brand, model,year)
        self.engine_cc = engine_cc

    def bike_details(self):
        self.display_details()
        print("Engine CC:",self.engine_cc)

v1 = Vehicle("Activa","ASDCODM",2022)
c1 = Car("TATA","Suv25",1988,"Petrol")
b1 = Bike("Royal Enfield","BSKDN51S",2002,"classic 350")

print("-------Vehival Details-----")
v1.display_details()

print("----------Car Details----")
c1.car_details()

print("------Bike Details-------")

b1.bike_details()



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


## Task 2 – Hospital Management System

class HospitalStaff:
    def __init__(self,staff_id,name,salary):
        self.staff_id = staff_id
        self.name = name
        self.salary = salary
    def staff_details(self):
        print("Staff ID:",self.staff_id)
        print("Name:",self.name)
        print("Salary:",self.salary)

class Doctor(HospitalStaff):
    def __init__(self, staff_id, name, salary,specialization,consultation_fees):
        super().__init__(staff_id, name, salary)
        self.specialization = specialization
        self.consultation_fees = consultation_fees

    def doctor_details(self):
        self.staff_details()
        print("Specialization:",self.specialization)
        print("Consultation Fees:",self.consultation_fees)

class Nurse(HospitalStaff):
    def __init__(self, staff_id, name, salary,department,shift):
        super().__init__(staff_id, name, salary)
        self.department = department
        self.shift = shift

    def nurse_details(self):
        self.staff_details()
        print("Department:",self.department)
        print("Shift:",self.shift)

d1 = Doctor(201,"Dr.Shashank",70000,"MBBS",4000)
n2 = Nurse(301,"Dr.Sherya",40000,"Surgical Nursing","Night")

print("----Doctor Details-------")
d1.doctor_details()

print("------Nurse Details-------")
n2.nurse_details()

## Task 3 – E-commerce Management System

class Product:
    def __init__(self,product_id,product_name,price):
        self.product_id = product_id
        self.product_name = product_name
        self.price = price

    def product_details(self):
        print("Product ID:",self.product_id)
        print("Product Name;",self.product_name)
        print("Price:",self.price)

class Electronic(Product):
    def __init__(self, product_id, product_name, price,warranty,brand):
        super().__init__(product_id, product_name, price)
        self.warranty = warranty
        self.brand = brand

    def electronic_details(self):
        self.product_details()
        print("Warranty:",self.warranty)
        print("Brand:",self.brand)

class Clothing(Product):
    def __init__(self, product_id, product_name, price,size,material):
        super().__init__(product_id, product_name, price)
        self.size = size
        self.material = material

    def clothing_details(self):
        self.product_details()
        print("Size:",self.size)
        print("Material:",self.material)


p1 = Product(401,"Laptop",60000)
e1 = Electronic(402,"Mouse",450,5,"Zebronics")
c1 = Clothing(403,"Shirt",5000,"M","Cloth")


print("----------Product Details-------")
p1.product_details()

print("-----------Electronic Details-------")
e1.electronic_details()

print("------------Clothing Details------")
c1.clothing_details()


## Task 4 – School Management System

class SchoolMember:
    def __init__(self,member_id,name,age):
        self.member_id = member_id
        self.name = name
        self.age = age
    def school_details(self):
        print("Member ID:",self.member_id)
        print("Name:",self.name)
        print("Age:",self.age)

class Subject(SchoolMember):
    def __init__(self, member_id, name, age,class_name,marks):
        super().__init__(member_id, name, age)
        self.class_name = class_name
        self.marks = marks
    def subject_details(self):
        self.school_details()
        print("Class Name:",self.class_name)
        print("Marks:",self.marks)

class Teacher(SchoolMember):
    def __init__(self, member_id, name, age,subject,salary):
        super().__init__(member_id, name, age)
        self.subject = subject
        self.salary = salary

    def teacher_details(self):
        self.school_details()
        print("Subject:",self.subject)
        print("Salary:",self.salary)

s1 = SchoolMember(101,"Aryan",15)
s2 = Subject(102,"Alok",16,"5th",60)
t1 = Teacher(103,"Sherya",25,"Math",45000)


print("-----School Details----------")
s1.school_details()

print("------ Subject Details---------")
s2.subject_details()

print("----------Teacher Details------")
t1.teacher_details()


## Task 5 – Hotel Management System

class Room:
    def __init__(self,room_number,room_type,price_per_day):
        self.room_number = room_number
        self.room_type = room_type
        self.price_per_day = price_per_day

    def display_room(self):
        print("Room Number:",self.room_number)
        print("Room Type:", self.room_type)
        print("Price Per Day:",self.price_per_day)

class DeluxeRoom(Room):
    def __init__(self,room_number,room_type,price_per_day,breakfast_included,extra_service_charge):
       super().__init__(room_number,room_type,price_per_day)
       self.breakfast_included = breakfast_included
       self.extra_service_charge = extra_service_charge

    def deluxeroom_display(self):
        self.display_room()
        print("Breakfast Included:",self.breakfast_included)
        print("Extra service charge:",self.extra_service_charge)

class SuiteRoom(Room):
    def __init__(self, room_number, room_type, price_per_day,number_of_bedrooms,swimming_pool):
        super().__init__(room_number, room_type, price_per_day)
        self.number_of_bedrooms = number_of_bedrooms
        self.swimmimg_pool = swimming_pool

    def display_suiteroom(self):
        self.display_room()
        print("Number of Room:",self.number_of_bedrooms)
        print("Swimming Room:",self.swimmimg_pool)

r1 = Room(1001,"Classic",5000)
d1 = DeluxeRoom(10002,"Standard",60000,"Yes",5000)
s1 = SuiteRoom(10003,"Executive",50000,15,"Yes")

print("-------Room Details--------")
r1.display_room()

print("------DeluxeRoom---------")
d1.deluxeroom_display()

print("--------SuiteRoom---------")
s1.display_suiteroom()













    












    
