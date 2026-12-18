
# Lambda Function in Python
# A lambda function is a small anonymous (nameless) function that can have any number of arguments but only one expression.

cal = lambda salary,bonus,tax: salary+bonus-tax
print(cal(20000,2000,1000))

demo = lambda a,b,c,d: a+b-c/d
demo(10,20,30,40)

cal = lambda a,b,c: a+b/c
print(cal(10,20,5))

add = lambda a,b,c: a+b+c
print(add(20,40,40))

square = lambda a: a*a
print(square(5))

even = lambda a: a % 2 == 0
print(even(8))

largest = lambda a,b: a if a > b else b
print(largest(30,20))

check = lambda x: "Even" if x % 2 == 0 else "Odd"

print(check(8))
print(check(7))

def square(x):
    print(x*x)
print(square(4))

square = lambda x: x*x
square(2)
print(square(2))

cala = lambda a,b:a+b/2*100
print(cala(20,50))


prices = [100,200,300]
demo = list(map(lambda x: x*2,prices))
print(demo)

pricess = [100,200,300,400,500]
demo2 = list(filter(lambda x: x > 200, pricess))
print(demo2)

print(sum(pricess))

print(max(pricess))

print(min(pricess))

from functools import reduce
product = reduce(lambda x,y: x*y,pricess)

print(product)





