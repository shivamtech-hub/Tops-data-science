
# What is SQL?
# SQL is a programming language used to store, manage, retrieve, update, and delete data from a database.

# what is database ?.
# A database is an organized collection of data that is stored electronically so that we can easily access, 
# manage, update, and retrieve information.

# What is DBMS?
# DBMS stands for Database Management System.
# DBMS is software that helps users create, store, manage, update, retrieve, and delete data in a database.

# what is RDBMS?.
# RDBMS stands for Relational Database Management System.
# RDBMS is a type of DBMS that stores data in tables (rows and columns) and connects
#  related tables using keys such as Primary Key and Foreign Key.

# What is the difference between DBMS and RDBMS?
# DBMS is software used to store, manage, retrieve, update, and delete data in a database.
# RDBMS is software that stores data in tables (rows and columns) and allows 
# relationships between tables using Primary Keys and Foreign Keys. 

# What is a Table in SQL?
# A table is a collection of related data organized into rows and columns in a database.

#  What is a Row in SQL?
# A row is a single record in a table that contains complete information about one person or item.

# what is a column in sql?
# A column is a vertical part of a table that stores one specific type of information about all records.

# 1. What is a Primary Key?
# A Primary Key is a column or combination of columns that uniquely identifies each record in a table. 
# It cannot contain/allow  duplicate or NULL values.

# 2. What is a Foreign Key?
# A Foreign Key is a column or combination of columns that creates 
# a relationship between two tables by referencing a Primary Key or a suitable Unique Key in another table.

# 3. What is a Candidate Key?
# A Candidate Key is a column or combination of columns that can uniquely identify each record in a table. 
# A table can have multiple Candidate Keys, but one is selected as the Primary Key.
# Candidate Key aisa column hota hai jo table ke har record ko uniquely identify kar sakta hai. 
# Ek table mein multiple Candidate Keys ho sakti hain, jinmein se ek ko Primary Key select kiya jata hai.


# 4. What is a Composite Key?
# A Composite Key is a key that uses two or more columns together to uniquely identify each record in a table.
# Composite Key mein do ya do se zyada columns ko combine karke ek unique record identify kiya jata hai.

# 5. What is a Unique Key?
# A Unique Key is a constraint that ensures all values in a column or combination of columns are unique.

# 6. What is a Constraint?
# A constraint is a rule applied to a table or column to control what type of data can be inserted, updated,
#  or stored in a database.
# Constraint ek rule hota hai jo database table ya column par apply kiya jata hai. Iska kaam data ko correct, 
# valid aur accurate rakhna hota hai.

# 2. What are the Different Types of SQL Constraints?
# There are five commonly taught SQL constraints:
# 1. PRIMARY KEY :- A Primary Key uniquely identifies each record in a table. It does not allow duplicate or NULL values.
# 2. FOREIGN KEY:- A Foreign Key connects two tables by referencing a Primary Key or suitable Unique Key in another table.
# 3. UNIQUE :- A UNIQUE constraint ensures that duplicate values are not allowed in a column or combination of columns.
# 4. NOT NULL :- NOT NULL ensures that a column cannot contain NULL values.(NOT NULL ka matlab hai ki column mein NULL value insert nahi kar sakte.)
# 5. CHECK :- CHECK ensures that values inserted into a column satisfy a specified condition. 
# (CHECK condition lagata hai ki salary zero se greater honi chahiye.)
# 6. DEFAULT :- DEFAULT automatically inserts a predefined value when no value is provided for a column.
# 7. AUTO_INCREMENT :- AUTO_INCREMENT automatically generates a new number for each inserted record in MySQL.


# 3. What is the Difference Between NULL, 0, and an Empty String?
# NULL = Missing or unknown value.
# 0 = A numeric value representing zero.
# Empty String ('') = A string containing zero characters.
# NULL represents a missing or unknown value, whereas 0 is an actual numeric value.
# NULL represents a missing or unknown value, whereas an empty string represents text containing zero characters.

# What is NOT NULL?
# NOT NULL is a SQL constraint that ensures a column cannot contain NULL values. Every record must have a value in that column.
# NOT NULL ek SQL constraint hai jo kisi column mein NULL value insert hone se rokta hai. 
# Matlab us column mein value dena compulsory hota hai.

# 1. What is DISTINCT in SQL?
# DISTINCT is used to retrieve only unique values from a table. It removes duplicate values from the result.
# DISTINCT is used to retrieve unique records by removing duplicate combinations from the query result.

# 2. What is the Difference Between WHERE and HAVING?
# WHERE is used to filter individual rows based on a specified condition.
# Q3. What is HAVING?
# HAVING is used to filter grouped records after GROUP BY.

# 1. What is ORDER BY in SQL?
# ORDER BY is used to sort records in ascending or descending order based on one or more columns.

# 2. What is GROUP BY in SQL?
# GROUP BY is used to group rows that having the same values in specified/one or more columns. 
# It is commonly used with aggregate functions such as COUNT(), SUM(), AVG(), MIN(), and MAX().

# 1. What is LIMIT in SQL?
# LIMIT is used to restrict the number of rows returned by a SQL query.
# LIMIT ka use query ke output mein records ki maximum number set karne ke liye hota hai. 
# Matlab jitne records chahiye, utne hi display kar sakte hain.

# 2. What is the SQL Execution Order of a Query?
# SQL execution order is the sequence in which SQL processes different clauses of a query to generate the final result.

# 3. What is the Use of WHERE Clause?
# WHERE clause is used to filter records based on a specified condition. It returns only those rows that satisfy the condition.

# 1. What is the AND operator in SQL?
# The AND operator is used to combine two or more conditions. It returns records only when all conditions are TRUE.

# 2. What is the OR operator in SQL?
# The OR operator is used to combine two or more conditions. It returns records when at least one condition is TRUE.

# 3. What is the IN operator in SQL?
# The IN operator is used to check whether a value matches any value in a given list.

# 1. What is the BETWEEN operator?
# The BETWEEN operator is used to find values within a specific range. It includes both the starting and ending values

# 2. What is the LIKE operator?
# The LIKE operator is used to search for a specific pattern in a column.

# 3. What are % and _ wildcards?
# Wildcards are special characters used with the LIKE operator to search for matching patterns.

# 4. How do you find NULL values in SQL?
# NULL represents a missing or unknown value in a database.

# 5. What is COALESCE()?
# COALESCE() returns the first non-NULL value from a list of expressions.
# COALESCE multiple values check karta hai aur jo pehli value NULL nahi hoti, usko return karta hai.

# 6. What is CASE in SQL?
# CASE is used to apply conditional logic in SQL. It returns different values based on different conditions.

# 7. How do you use CASE for categorization?
# CASE is used for categorization by dividing records into different groups based on specified conditions.

# 1. What are Aggregate Functions in SQL?
# Aggregate functions perform calculations on multiple rows and return a single result.

# 2. What is the difference between COUNT(*) and COUNT(column)?
# COUNT(*) counts all rows in a table, including rows containing NULL values.
# COUNT(column) counts only non-NULL values in that particular column. 

# 3. What is the difference between COUNT(), SUM(), and AVG()?
# COUNT()	Counts non-NULL values (or all rows with *)
# SUM()	Adds numeric 
# AVG() Calculates the average of non-NULL numeric values

# 4. What is the difference between Aggregate and Scalar Functions?
# Aggregate functions: Perform calculations on multiple rows and return one result for a group.
# Scalar functions: Perform operations on individual values and return a result for each row.

# 1. What is a JOIN in SQL?
# A JOIN is used to combine data from two or more tables based on a related column between them.

# 2. Why are JOINs used in SQL?
# JOINs are used to retrieve related information stored in different tables.

# 3. What is an INNER JOIN?
# INNER JOIN returns only the matching records from both tables.

# 4. What is a LEFT JOIN?
# LEFT JOIN returns all records from the left table and matching records from the right table. 
# If no match exists, right-table columns return NULL.

# 5. What is a RIGHT JOIN?
# RIGHT JOIN returns all records from the right table and matching records from the left table.
# If no match exists, left-table columns return NULL.

# 6. What is a FULL OUTER JOIN?
# FULL OUTER JOIN returns all records from both tables. It includes matching and non-matching records.
#  Missing matching values are returned as NULL.

# 7. What is a CROSS JOIN?
# CROSS JOIN returns the Cartesian product of two tables. 
# Every row from the first table is combined with every row from the second table.
# CROSS JOIN mein first table ki har row second table ki har row ke saath combine hoti hai.

# 8. What is a SELF JOIN?
# SELF JOIN is used to join a table with itself. It is useful when records in the same table are related to each other.
# SELF JOIN mein ek hi table ko usi table ke saath JOIN karte hain. 
# Iska use employee-manager relationship find karne ke liye hota hai.

# 1. What is the difference between INNER JOIN and LEFT JOIN? 
# INNER JOIN: Returns only matching records from both tables.
# - LEFT JOIN: Returns all records from the left table and matching records from the right table.
#  If no match exists, right-table columns contain NULL.

# 2. When would you use a LEFT JOIN instead of an INNER JOIN?
# Use LEFT JOIN when you want all records from the main table, 
# even if matching records are not available in the second table.
# Jab humein left table ka complete data chahiye, chahe second table mein matching record available ho ya nahi,
# tab LEFT JOIN use karte hain.

# 3. What happens if there are duplicate matching values in a JOIN?
# If duplicate matching values exist in a JOIN, SQL returns multiple rows for each matching combination.
# Agar JOIN ke common column mein duplicate values hain, toh matching combinations ke according multiple rows return hoti hain. 
# SQL automatically duplicates remove nahi karta.

# 1. What is a One-to-Many Relationship?
# A one-to-many relationship occurs when one record in the first table can be associated with multiple records in the second table, 
# but each record in the second table belongs to one record in the first table.
# One-to-many relationship ka matlab hai ek parent record ke saath multiple child records connected ho sakte hain.

# 2. What is a Many-to-Many Relationship?
# A many-to-many relationship occurs when multiple records in the first table can be
#  associated with multiple records in the second table.
# Many-to-many relationship mein first table ka ek record second table ke multiple records se connected hota hai,
# aur second table ka ek record bhi first table ke multiple records se connected ho sakta hai.

# 3. How do you find records that exist in one table but not another?
# We use LEFT JOIN with IS NULL to find records that exist in one table but do not have matching records in another table.
# Jab humein first table ke aise records find karne hote hain jinka second table mein matching record nahi hai, 
# tab LEFT JOIN aur IS NULL use karte hain.

# 4. How can a JOIN accidentally duplicate your results?
# A JOIN can produce duplicate-looking rows when multiple records in one or both tables match the same join key.
# Jab JOIN ke common column mein multiple matching records hote hain, toh output mein same employee ya customer 
# multiple times appear ho sakta hai.
 
# 1. What is a Subquery?
# A subquery is a query written inside another SQL query. It is also called an inner query or nested query.
# Subquery ka matlab hai ek SQL query ke andar doosri SQL query likhna. Inner query ka result outer query use karti hai.

# 2. What is a Correlated Subquery?
# A correlated subquery is a subquery that depends on the outer query. It uses a column from the outer query.
# Correlated subquery outer query ke data par depend karti hai. Ismein inner query outer query ke column ko reference
# karti hai.

# 3. What is the difference between a Subquery and a JOIN?
# Subquery uses one query inside another query.
# JOIN combines data from multiple tables using related columns.

# 4. What is a CTE? (common table expression)
# A CTE is a temporary named result set that is defined using the WITH keyword and used within a single SQL statement.

# 5. What is the syntax of a CTE?
WITH cte_name AS (SELECT column1, column2
FROM table_name
WHERE condition)
SELECT * FROM cte_name;

# 6. What are the advantages of using a CTE?
# CTEs make complex SQL queries easier to read, organize, maintain, and reuse within a query.
# CTE complex SQL queries ko simple, readable aur manageable banata hai.

# 7. Can a CTE be used multiple times in a query?
# Yes, a CTE can be referenced multiple times within the same SQL statement.
# Haan, ek hi CTE ko same SQL query mein multiple times reference kar sakte hain.

# 8. What is a Recursive CTE?
# A recursive CTE is a CTE that refers to itself to repeatedly 
# generate or retrieve data until a stopping condition is reached
# Recursive CTE apne aap ko repeatedly call karta hai. Iska use hierarchical data, employee-manager relationships, 
# and date sequences generate karne ke liye hota hai.

# 9. What is the difference between a CTE and a Temporary Table?
# A CTE is a named result set available within a single SQL statement
# A Temporary Table is a database table created temporarily to store data for use across multiple 
# SQL statements within its session.

# 10. What is the difference between a CTE and a View?
# A CTE is a temporary named result set used within one SQL statement.
# A View is a saved SQL query that can be accessed repeatedly like a virtual table.

# 1. What is a Window Function?
# A window function performs calculations on a group of related rows without combining them into a single row.
# It returns a result for every row.
# Window function ka use multiple rows par calculation karne ke liye hota hai, lekin ye original rows ko delete ya combine nahi karta.
# Har row ka result alag show karta hai.

# 2. How is a Window Function different from GROUP BY?
# GROUP BY combines multiple rows into one summary row, whereas a window function keeps
#  all original rows and performs calculations on them.
# GROUP BY rows ko combine karke summary deta hai.
# Window function rows ko combine nahi karta, har employee ki details show karta hai.

# 3. What is PARTITION BY?
# PARTITION BY divides rows into separate groups and performs calculations within each group.
# PARTITION BY data ko groups mein divide karta hai, jaise IT department alag aur HR department alag.

# 4. What is ORDER BY inside a Window Function?
# ORDER BY inside a window function determines the order in which rows are processed for the window calculation.
# ORDER BY decide karta hai ki window function rows ko kis order mein process karega, jaise highest salary first ya lowest salary first.

# 5. What is ROW_NUMBER()?
# ROW_NUMBER() assigns a unique sequential/serial number to each row based on the specified ordering.
# ROW_NUMBER() har row ko unique number deta hai. Agar do employees ki salary same bhi ho,
# tab bhi unko different row numbers milenge.

# 6. What is RANK()?
# RANK() assigns a rank to each row based on the specified ordering.
#  Rows with equal values receive the same rank, and the next rank is skipped.
#  Rank() me Agar do employees ki salary same hai, to unko same rank milegi. Uske baad next rank skip ho jayegi

# 7. What is DENSE_RANK()?
# DENSE_RANK() assigns the same rank to equal values but does not skip the next rank.
# Dense_rank() me Agar do employees ki salary same hai, to unko same rank milegi. Lekin next rank skip nahi hogi.

# 8. Difference between ROW_NUMBER(), RANK(), and DENSE_RANK()

SELECT name,salary,ROW_NUMBER() OVER(
ORDER BY salary DESC) AS row_num,
RANK() OVER(ORDER BY salary DESC) AS salary_rank,
DENSE_RANK() OVER(ORDER BY salary DESC) AS den_rank
FROM employees_datatable;

# 9. What is LAG()?
# LAG() is a window function that accesses a value from a previous row without using a self JOIN.

# 10. What is LEAD()?
# LEAD() is a window function that accesses a value from the next row without using a self JOIN.

# Q1. How do you calculate a Running Total?
# A running total is the cumulative sum of values calculated row by row in a specific order.
# Running Total ka matlab hai har new row ki value ko previous rows ke total mein add karte jaana.

SELECT sales_id,sales_date,amount,
SUM(amount) OVER(ORDER BY sales_date
ROWS BETWEEN UNBOUNDED PRECEDING AND CURRENT ROW ) AS running_total
FROM sales;

# Q2. How do you calculate a Moving Average?
# A moving average calculates the average of a fixed number of consecutive rows.
# Moving Average ka matlab hai current row aur usse pehle ki kuch rows ka average calculate karna.
# For example, a 3-day moving average calculates the average of the current day and previous two days.

SELECT sales_date,amount,
ROUND( AVG(amount) OVER(ORDER BY sales_date
ROWS BETWEEN 2 PRECEDING AND CURRENT ROW), 2 ) AS moving_average
FROM sales;

# Q3. How do you find the Top 3 Products within each Category?
# We use the DENSE_RANK() or ROW_NUMBER() window function with PARTITION BY to find the top 3 products within each category.

# Q4. Q. How do you calculate each customer's percentage contribution to total sales?
# Customer percentage contribution shows how much each customer contributes to the company's total sales, 
# expressed as a percentage.

SELECT order_id,customer_name,
SUM(order_amount) AS customer_sales,
ROUND( SUM(order_amount) * 100.0 /
SUM(SUM(order_amount)) OVER(),2) AS percentage
FROM orders_data
GROUP BY order_id, customer_name;

# Q5. How do you find the first and latest transaction for each customer?
# We use ROW_NUMBER() with PARTITION BY to identify the first and latest transaction of every customer.

WITH transactions AS (SELECT order_id,emp_id,order_date,order_amount,
ROW_NUMBER() OVER(PARTITION BY emp_id
ORDER BY order_date, order_id) AS first_order,
ROW_NUMBER() OVER(PARTITION BY emp_id
ORDER BY order_date DESC, order_id DESC) AS latest_order
FROM orders_data)
SELECT * FROM transactions
WHERE first_order = 1
OR latest_order = 1
ORDER BY emp_id, order_date;

# Q6. What is Normalization in SQL?
# Normalization is the process of organizing data into multiple related tables to 
# reduce data duplication and improve data consistency.
# Normalization ka matlab hai database ke duplicate data ko reduce karna aur data ko 
# properly different related tables mein organize karna.

# 1. What are 1NF, 2NF, and 3NF?
# Normalization is the process of organizing database tables to reduce duplicate data and improve data consistency.
# Normalization ka matlab hai database ke duplicate data ko kam karna aur data ko properly multiple tables mein organize karna. 

# 1NF – First Normal Form
# Each  column should contain only one atomic (single) value. There should be no multiple values in one cell.
# Ek cell ke andar sirf ek value honi chahiye.

# 2NF – Second Normal Form
# A table must be in 1NF, and every non-key column must depend on the whole candidate key, not just part of a composite key.
# Agar primary key multiple columns se bani hai, toh non-key columns ka relation poori key ke saath hona chahiye.

# 3NF – Third Normal Form
# A table must be in 2NF, and non-key columns should not depend on other non-key columns.
# Non-key column kisi doosre non-key column par depend nahi hona chahiye.

# 2. What is Denormalization?
# Denormalization is the process of combining tables or adding redundant data to improve read/query performance.
# Denormalization mein hum related tables ka data combine kar sakte hain ya duplicate information store kar sakte hain, 
# taaki data jaldi retrieve ho.

# 3. What is an Index?
# An index is a database object that helps retrieve records faster from a table.
# Index ek special database structure hai jo data ko jaldi search karne mein help karta hai.

# 4. How does an Index improve Query Performance?
# An index improves query performance by allowing the database to locate records without scanning 
# every row of a table in many cases.
# Without an index, database ko bahut saari rows check karni pad sakti hain.
# Index use karne par database efficiently required records locate kar sakta hai.

# 5. What are the Disadvantages of Indexes?
# Indexes improve read performance, but they also require additional storage and can slow down 
# INSERT, UPDATE, and DELETE operations.
# Index search ko fast karta hai, lekin iske kuch disadvantages bhi hain.

# Main Disadvantages:
#1. Extra Storage: Indexes require additional disk space.
#2. Slower INSERT: Database needs to update the index when new records are inserted.
#3. Slower UPDATE: Changes to indexed columns require index maintenance.
#4. Slower DELETE: The corresponding index entries must also be removed.
#5. Maintenance: Too many unnecessary indexes can increase database maintenance costs.

# 6. What is a Clustered Index?
# A clustered index determines the physical organization of table rows according to the indexed key.
# Clustered index table ke actual data ko indexed key ke according organize karta hai.

# 7. What is a Non-Clustered Index?
# A non-clustered index is a separate index structure that stores indexed column 
# values and pointers to the corresponding table records.
# Non-clustered index actual table data ko physically organize nahi karta. Ye alag index structure maintain karta hai jo 
# original records tak pahunchne mein help karta hai.

# 8. What is a View?
# A view is a virtual table based on the result of a SQL query.
# View ek virtual table hota hai jo existing table ke data se banta hai. Isme hum complex query
#  ko save karke baar-baar use kar sakte hain.

CREATE VIEW it_employees AS
SELECT emp_id,name,department,salary
FROM employees_datatable
WHERE department = 'IT';
# use view:-
SELECT * FROM it_employees;

# 9. What is a Stored Procedure?
# A stored procedure is a collection of SQL statements stored in the database that can be executed whenever required.
# Stored Procedure SQL queries ka ek group hota hai jo database mein save rehta hai. Jab bhi zarurat ho,
#  hum usko CALL karke execute kar sakte hain.

DELIMITER //
CREATE PROCEDURE GetEmployees()
BEGIN
SELECT * FROM employees_datatable;
END //
DELIMITER ;

DELIMITER //
CREATE PROCEDURE GetDepartmentEmployees(
    IN dept_name VARCHAR(50))
BEGIN SELECT * FROM employees_datatable
WHERE department = dept_name;
END // DELIMITER ;

CALL GetDepartmentEmployees('IT');

# 

