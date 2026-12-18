
### Inheritance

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
    def coding(self):
        print("Develper is writing python code")

class DataAnalyst(Employee):
    def data_analyst(self):
        print("Analyst is analyzing company data")

emp1 = Developer(101,"Shivam",55000)
emp2 = DataAnalyst(201,"Amit",45000)

emp1.display_details()
emp1.coding()

print("-----------")
emp2.display_details()
emp2.data_analyst()

## using super() inheritance

# class Employee:
#     def __init__(self,name,salary):
#         self.name = name
#         self.salary = salary

# class Developer(Employee):
#     def __init__(self, name, salary,language):
#         super().__init__(name, salary)
#         self.language = language

#     def display_details(self):
#         print("Name:",self.name)
#         print("Salary:",self.salary)
#         print("Language:",self.language)


# emp1 = Developer("Shivam",50000,"python")
# emp2 = Developer("Amit",45000,"Java")
# emp3 = Developer("Sherya",60000,"CC++")
# emp4 = Developer("Rohit",55000,"R")

# emp1.display_details()
# emp2.display_details()
# emp3.display_details()
# emp4.display_details()


class Employee:
    def __init__(self,name,salary):
        self.name = name
        self.salary = salary

class Developer(Employee):
    def __init__(self, name, salary,language):
        super().__init__(name, salary)
        self.language = language

    def display_details(self):
        print("Employee ID:",101,end=" | ")
        print("Name:","Shivam",end=" | ")
        print("Salary:",50000)


dev1 = Developer(101,"Shivam",55000)
dev2 = Developer(102,"Virat",45000)
dev3 = Developer(103,"Abhi",60000)
dev4 = Developer(104,"Smith",47000)


dev1.display_details()
dev2.display_details()
dev3.display_details()
dev4.display_details()



class Employee:
    def  __init__(self,emp_id,name,salary):
        self.emp_id = emp_id
        self.name = name
        self.salary = salary
    def display_details(self):
        print("Employee ID:",self.emp_id)
        print("Name:",self.name)
        print("Salary:",self.salary)

emp1 = Employee(101,"Naman",45000)
emp2 = Employee(102,"Akashdeep",50000)
emp3 = Employee(103,"Hardik",60000)

emp1.display_details()
emp2.display_details()
emp3.display_details()

class Employee:
    def __init__(self,emp_id,name,department,salary):
        self.emp_id = emp_id
        self.name = name
        self.department = department
        self.salary = salary

    def display_details(self):
        print("Employee ID:",self.emp_id, end= "    ")
        print("Name:",self.name,end= "   ")
        print("Department:",self.department,end= "   ")
        print("Salary:",self.salary,end= "    ")

emp1 = Employee(201,"Kunal","IT",45000)
emp2 = Employee(202,"Smriti","Cricket",50000)
emp3 = Employee(203,"Jeminah","Cricket",60000)


class Employee:
    def __init__(self,emp_id,name,department,salary):
        self.emp_id = emp_id
        self.name = name
        self.department = department
        self.salary = salary

    def display_details(self):
        print("Employee ID:",self.emp_id, end= "    ")
        print("Name:",self.name,end= "   ")
        print("Department:",self.department,end= "   ")
        print("Salary:",self.salary,end= "    ")

class Developer(Employee):
    def __init__(self, emp_id, name, department, salary,language):
        super().__init__(emp_id, name, department, salary)
        self.language = language

    def coding(self):
        print("programming language:",self.language)

emp1 = Developer(301,"Aman","IT",45000,"Python")
emp2 = Developer(302,"Dhruv","HR",40000,"Java")
emp3 = Developer(303,"Arpit","Finance",60000,"C")
dev4 = Developer(304,"Rahul","Sales",55000,"SQL")

emp1.display_details()
emp1.coding()


emp2.display_details()
emp2.coding()


emp3.display_details()
emp3.coding()

dev4.display_details()
dev4.coding()












