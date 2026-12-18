## 1. text Type

## string

employee_name = "Shivam"
department = "IT"
city = "surat"

print(employee_name)
print(department)
print(city)
print(type(employee_name))

## 2. numeric type(int,float,complex)

##(i)  Integer :- Integer stores whole numbers without decimal points.


employee_id = (101)
age = 50
salary = 45000
print(employee_id)
print(age)
print(salary)
print(type(employee_id))


## (ii) float:- Float stores numbers with decimal points.

product_price = 499.50
employee_rating = 4.5
discount = 10.75

print(product_price)
print(employee_rating)
print(discount)
print(type(product_price))


# (iii) complex:- Complex stores numbers having real and imaginary parts. It uses j to represent the imaginary part.

number = 10 + 5j

print(number)
print(type(number))
print(number.real)
print(number.imag)


# ## 3. Boolean:- : Boolean stores only two values: True or False 

employee_name = "Shivam"
is_present = True

print(employee_name)
print(is_present)
print(type(is_present))

salary = 50000

print(salary > 30000)

## Sequence types store multiple elements in an ordered manner. Each element can be accessed using an index.
##### 5. sequence type:- list, tuple, range.

## (A) list:- List stores multiple values in a single variable. It is an ordered and changeable collection. It allows duplicate values.

employees  = ["Amit","Rahul","Priya"]

employees.append("Shivam")
employees[0] = "Rohit"

print(employees)

## (B) tuple :- Tuple stores multiple values. It is an ordered collection, but its elements cannot be changed after creation.

department = ("IT","HR","Finance")

print(department)
print(department[0])
print(type(department))

## (C) String – str :- String is an ordered sequence of characters used to store text.

company = "Anaya"

print(company[0])
print(company[1])
print(type(company))

## (D) Range – range :- Range generates a sequence of numbers, commonly used in loops.

for number in range(1,6):
    print(number)


number = range(0,10) 
print(number)
print(type(number))

for i in number:
    print(i)


## (E) Bytes – bytes:- Bytes stores immutable sequences of integers representing binary data (0–255).
## Hinglish: Bytes ka use binary data store karne ke liye hota hai, jaise file ya image processing mein.

data = bytes([65,66,67])

print(data)
print(type(data))


## 5. Mapping Type – dict :-Dictionary mein data Key aur Value ke format mein store hota hai. Jaise employee ka name, ID, salary etc.

employee = {"emp_id": 101,
            "name":"Shivam",
            "department": "IT",
            "salary":50000}
print(employee["emp_id"])
print(employee["name"])
print(employee["department"])
print(employee["salary"])
print(type(employee))

## 6.(A) Set Types :- Set stores multiple unique elements in single variable. It is  an unordered collection. Duplicate values are automatically removed.

employees_id = {101,102,103,104,101,102,105,103}

print(employees_id)
print(type(employees_id))

## (B)Frozen Set – frozenset:- Frozenset is an immutable version of a set. We cannot add or remove elements after creation.

department = frozenset(["IT","HR","Finance"])
print(department)
print(type(department))

## 7. None Type – NoneType :- None represents the absence of a value or a value that is currently not available.
# Jab kisi variable mein abhi koi actual value available nahi hoti, tab None use kar sakte hain.

employee_name = "Amit"
manager_name = None

print(employee_name)
print(manager_name)
print(type(employee_name))


## 8. Binary Types – Complete Understanding 
# bytes	Immutable binary data
# bytearray	Mutable binary data
# memoryview Provides access to binary data without copying it

data1 = bytes([65, 66, 67])

data2 = bytearray([65, 66, 67])
data2[0] = 90

data3 = memoryview(data1)

print(data1)
print(data2)
print(data3[0])

# 1. List – A list is an ordered and mutable collection that stores multiple elements. It allows duplicate values and  different data types.

employee = ["Amit","Rahul","Priya","Shivam"]

print(employee)

# 1. append() :- Adds one element at the end of the list.

employee = ["Amit","Rahul","Sherya"]

employee.append("Priya")
print(employee)

# 2. insert() :- nserts an element at a specific index.

employees = ["Amit", "Rahul", "Priya"]

employees.insert(1, "Virat")

print(employees)

## 3. remove() :- Removes the first occurrence of a specified value.

employee = ["Tanvi","Mukesh","Payal"]

employee.remove("Mukesh")
print(employee)

# 4. pop() :- Removes and returns an element from a specified index. If no index is provided, it removes the last element.

employee = ["Amit","Rahul","Sherya","Priya"]

removed_employee = employee.pop(1)

print("Removed:",removed_employee)
print("Remaining:",employee)

# 5. sort() :- Sorts the original list in ascending order by default.

salaries = [50000,40000,60000,30000,20000,80000,900000]

salaries.sort()
print(salaries)

# Descending order:

salaries.sort(reverse=True)
print(salaries)

# 6. reverse() :- Reverses the order of elements in the original list.

employee = ["Amit","Rohit","Tilak"]

employee.reverse()
print(employee)

# 7. count() :- Returns how many times a specified element appears in a list.

department = ["IT","HR","Finance","Account","IT","HR","IT"]

print(department.count("IT"))

# 8. index() :- Returns the index of the first occurrence of a specified value.

employee = ["Amit","Ishan","Priya","Smiriti"]

print(employee.index("Amit"))
print(employee.index("Smiriti"))

# 9. clear() :- Removes all elements from the list.

employee = ["Amit","Sherya","Priya","Ishan"]

employee.clear()
print(employee)

# 10. sorted() :- Returns a new sorted list without modifying the original list.

salaries = [50000,60000,40000,30000,70000,80000]

new_salaries = sorted(salaries)

print("Original:",salaries)
print("Sorted:",new_salaries)

# 11. len() :- Returns the total number of elements in a collection.

employees = ["Amit","Naman","Jasprit","Aryan"]

print(len(employees))

# B. List indexing and slicing

employees = ["Amit","Rahul","Priya","Shivam"]

print(employees[0])
print(employees[-2])
print(employees[1:3])



##### 2. Tuple – tuple :- A tuple is an ordered and immutable collection that stores multiple elements. It allows duplicate values.

employees = ("Amul","Jasprit","Ayesh")
print(employees)
print(type(employees))

## A. Tuple methods

# 1. count() :- Returns the number of times a particular value appears in a tuple.

department = ("IT","HR","IT","HR","Finance")

print(department.count("IT"))

# 2. index() :- Returns the index of the first occurrence of a specified value.

employees = ("Amit","Rahul","Priya","Shivam")

print(employees.index("Priya"))

## B. Tuple operations

# 3. len() :- Returns the total number of elements.

employees = ("Rohit","Virat","MS")

print(len(employees))

# 4. Accessing elements

employees = ("Avika","Vidya","Priya")

print(employees[0])
print(employees[-1])

# 5. Slicing

employees = ("Riyansh","Parag","Shivam")

print(employees[1:2])

# 6. Concatenation (+) :- Joins two tuples into a new tuple.

it_employees = ("Riyansh","Priyansh","Aryan")
hr_employees = ("Priya","Sherya","Riya")

all_employee = it_employees + hr_employees

print(all_employee)

# 7. Repetition (*) :- Repeats tuple elements a specified number of times.

department = ("IT","HR")
print(department * 2)

# C. How to update tuple values?
# Tuple is immutable, so you cannot directly use append(), remove() or assignment to change its elements.
# However, you can convert it into a list, modify it, and convert it back.

employees = ("Amit","Rahul","Priya")

temp = list(employees)
temp.append("Aryan")

employees = tuple(temp)
print(employees)



###   3. Set :– A set is an unordered and mutable collection of unique elements. It does not allow duplicate values.

employees = {"Mohit","Rahul","Priya"}

print(employees)
print(type(employees))

## A. Set methods 

# 1. add() :- Adds one new element to a set.

employees = {"Amit","Priya","Rohit"}

employees.add("Prince")

print(employees)

# 2. update() :- Adds multiple elements from another iterable into a set.

employees = {"Amit","Prince","Rohit"}

employees.update(["Priya","Shivam","Naman"])
print(employees)

# 3. remove() :- Removes a specified element. Raises a KeyError if the element does not exist.

employees = {"Amit","Prince","Rohit","Naman"}

employees.remove("Rohit")
print(employees)

# 4. discard() :- Removes a specified element if it exists. Does not raise an error if the element is missing.

employees = {"Aman","Rohit","Riya","Priyansh"}

employees.discard("Priyansh")
print(employees)

# 5. pop() :- Removes and returns an arbitrary element from the set.

employees = {"Ranveer","Naman","Rohit"}

removed =  employees.pop()

print("Removed:",removed)
print("Remaining:",employees)

# 6. clear() :- Removes all elements from the set.

employees = {"Aman","Mohit","Priya"}

employees.clear()
print(employees)

# B. Set mathematical operations :- These operations are especially useful in company data analysis.

## 7. union() :- Returns all unique elements from both sets.

it_employees = {"Amit", "Rahul", "Priya", "Shivam"}
hr_employees = {"Priya", "Shivam", "Rohit", "Neha"}

result = it_employees.union(hr_employees)

print(result)
print(it_employees | hr_employees)

# 8. intersection() :- Returns only the common elements present in both sets.
# Dono departments mein common employees find karta hai.

it_employees = {"Amit", "Rahul", "Priya", "Shivam","Vivek","Akash"}
hr_employees = {"Priya", "Shivam", "Rohit", "Neha","Akash"}

result = it_employees.intersection(hr_employees)

print(result)

## 9. difference() :- Returns elements present in the first set but not in the second set.
# First set ke woh employees find karta hai jo second set mein available nahi hain.

it_employees = {"Amit", "Rahul", "Priya", "Shivam","Vivek","Akash"}
hr_employees = {"Priya", "Shivam", "Rohit", "Neha","Akash"}

result = it_employees.difference(hr_employees)

print(result)
print(it_employees - hr_employees)


## 10. symmetric_difference():- Returns elements that are present in either set, but not in both sets.
# Dono sets ke unique employees find karta hai, lekin common employees ko remove kar deta hai.

it_employees = {"Amit", "Rahul", "Priya", "Shivam","Vivek","Akash"}
hr_employees = {"Priya", "Shivam", "Rohit", "Neha","Akash"}

result = it_employees.symmetric_difference(hr_employees)

print(result)

## C. Other useful set operations

# 11. len():- Returns the number of unique elements in a set.

employee = {"Abhi","Pratik","Aryan"}

print(len(employee))

# 12. issubset():- Checks whether all elements of one set exist in another set.

project_team = {"Amit","Sherya"}
all_employee = {"Amit","Aryan","Sherya","Priyansh"}

print(project_team.issubset(all_employee))

# 13. issuperset() :- Checks whether a set contains all elements of another set.

all_employee = {"Aman","Rohit","Priya","Naman"}
project_team = {"Naman","Rohit"}

print(all_employee.issuperset(project_team))

# 14. isdisjoint() :- Checks whether two sets have no common elements.

it = {"Amit","Rahul"}
finance = {"Priya","Sherya"}

print(it.isdisjoint(finance))



##### 4. Dictionary – dict :- A dictionary is a mutable collection that stores data in key-value pairs. Keys must be unique.

employee = {"emp_id": 101,"name":"Shivam","department":"IT","salary":50000}

print(employee)
print(type(employee))

## 1. keys() :- Returns all keys from a dictionary.

employee = {"emp_id": 101,"name": "Shivam","salary":50000}

print(employee.keys())

## 2. values() :- Returns all values from a dictionary.

print(employee.values())

# 3. items() :- Returns all key-value pairs as tuples.

print(employee.items())

# 4. get() :- Returns the value associated with a specified key. If the key does not exist, it returns None by default instead of raising a KeyError.

employee = {"emp_id": 101,"name": "Shivam","salary":50000}

print(employee.get("name"))
print(employee.get("city"))
print(employee.get("city","Not Available"))

# 5. update() :- Adds new key-value pairs or updates existing values.

employee = {"emp_id": 101,"name": "Shivam","salary":50000}

employee.update({"salary":6000,"city":"surat"})
print(employee)

# 6. setdefault() :- Returns the value of a key. If the key does not exist, inserts the key with the specified default value.

employee = {"name":"Amit","department":"IT"}

result = employee.setdefault("city","Surat")

print(result)
print(employee)

employee.setdefault("department", "HR")

print(employee["department"])

# 7. copy() :- Creates a shallow copy of a dictionary.

employee = {"name":"Shivam",
            "salary": 45000}

new_employee = employee.copy()

print(employee)
print(new_employee)

# 8. pop() :- Removes a specified key and returns its value.

employee = {"name":"Shivam",
            "salary":50000,
            "department":"IT"}

removed = employee.pop("salary")

print("Removed salary:",removed)
print(employee)

## 9. popitem() :- Removes and returns the last inserted key-value pair.

employee = {"name":"Amit",
            "salary":80000,
            "department":"IT"}

print(employee.popitem())
print(employee)

# 10. clear() :- Removes all key-value pairs from the dictionary.

employee = {"name":"Sherya",
            "salary": 50000}

employee.clear()
print(employee)

# 11. len() :- Returns the number of key-value pairs in the dictionary.

employee = {"name": "Priya",
            "salary":45000,
            "department": "IT"}

print(len(employee))

# 12. fromkeys() :- Creates a new dictionary using the given keys and a common default value.

employee = ["Amit","Rahul","Priya"]

result = dict.fromkeys(employee,"IT")

print(result)

## B. Accessing and updating dictionary values

employee = {"name":"Shivam",
            "salary": 45000,
            "department":"IT"}

print(employee["name"])

employee["salary"]= 65000
employee["city"] = "surat"

print(employee)

# C. Dictionary loop – real-world use

employee = {"Emp_id": 101,
            "name": "Mohit",
            "department":"IT",
            "Salary":55000}
for key, value in employee.items():
    print(key,":",value)

## set functions 

A = {10,20,30,40,50}
B = {30,40,50,60,70,80}

print(A.symmetric_difference(B))

A = {20,30,40,50,60,70,80}
B = {30,40,50,60,80,90,70,10}

print(A.union(B))

a = {10,20,30,40,50,60,70}
b = {20,30,40,50,60,70,80,90}

print(a.intersection(b))

a = {40,50,60,70,80,90}
b = {50,60,70,80,30}

print(a.difference(b))

### Arithmetic Operators:-Arithmetic operators are used to perform mathematical calculations such as addition,subtraction,multiplication,
# division, and finding remainders.

## 1. Addition Operator (+) :- Addition operator is used to add two or more values.

branch1_sales = 555000
branch2_sales = 450000

total_sales = branch1_sales + branch2_sales

print("Total sales:",total_sales)

## 2. Subtraction Operator (-) :- Subtraction operator is used to subtract one value from another value.

selling_price = 1500
purchase_price = 1050

profit = selling_price - purchase_price

print("Profit:",profit)


## 3. Multiplication Operator ():- Multiplication operator is used to multiply two or more values.


product_price = 25000
quantity = 20

total_revenue = product_price * quantity

print("Total Revenue:",total_revenue)

## 4. Division Operator (/) :- Division operator is used to divide one number by another number. It returns a float result.

yearly_sales = 1200000
months = 12

average_sales = yearly_sales/months

print("Average_sales:",average_sales)


## 5. Floor Division Operator (//) :- Floor division returns the quotient rounded down to the nearest integer (or lower whole value).

total_product = 105
product_per_box = 10

total_boxes = total_product//product_per_box

print("Complete Boxes:",total_boxes)

## 6. Modulus Operator (%) :- Modulus operator returns the remainder after division.

total_product = 105
product_per_box = 10

remaining_product = total_product%product_per_box
print("Remaining Products:",remaining_product)

employee = 105
if employee % 2 == 0:
    print("Even Employee ID")
else:
    print("Odd Employee ID")

# 7. Exponentiation Operator/ Power (**) :- Exponentiation operator is used to calculate the power of a number.

initial_amount = 10000
growth_rate = 2
years = 3

final_amount = initial_amount * (growth_rate ** years)

print("Final Amount:",final_amount)


## Comparison Operators : 
## Comparison operators are used to compare two values. They return a Boolean result: True or False.

# 1. Equal to Operator (==) :- Checks whether two values are equal.

employee_department = "IT"

print(employee_department == "IT")

employee_salary = 50000
if employee_salary == 50000:
    print("Salary Matched")
else:
    print("Salary not matched")

## 2. Not Equal to Operator (!=) :- Checks whether two values are different.

employee_salary = 45000
expected_salary = 50000
print(employee_salary != expected_salary)

## 3. Greater Than Operator (>):- Checks whether the left value is greater than the right value.

employee_sales = 150000
sales_target = 1000000

if employee_sales > sales_target:
    print("Target Achieved")
else:
    print("Target Not Achieved")

## 4. Less Than Operator (=) :- The less than operator checks whether the left-side value is smaller 
# than the right-side value. It returns True or False.

employee_sales = 100000
sales_target = 1000000

if employee_sales > sales_target:
    print("Employee Eligible for bouns")

else:
    print("Employee NOt Eligible")


## Logical Operators :- Logical operators are used to combine two or more conditions and return a Boolean result (True or False).

## AND Operator (and)

employee_salary = 50000
experience = 3

if employee_salary >= 30000 and experience >= 2:
    print("Employee Eligible for promotion")
else:
    print("Employee Not Eligible")

income = 50000
credit_score = 750
employed = True

if income >= 40000 and credit_score >= 700 and employed == True:
    print("Loan Approved")
else:
    print("Loan Rejected")

product_price = 4000
rating = 5

if product_price < 5000 and rating >= 4:
    print("Product Accepted")
else:
    print("Product Rejected")

## OR Operator (or) :- The OR operator returns True if at least one condition is True. It returns False only when both conditions are False.

department = "IT"
salary = 40000

if department == "IT" or salary >= 60000:
    print("Employee salected")
else:
    print("Employee Not selected")

payment_method = "UPI"

if payment_method == "UPI" or payment_method == "Card":
    print("Payment Accepted")
else:
    print("Payment Method Not Supported")

purchase_amount = 5000
premium_member = True

if purchase_amount >= 10000 or premium_member == True:
    print("Discount Available")
else:
    print("No Discount")

## NOT Operator (not) :- 























































