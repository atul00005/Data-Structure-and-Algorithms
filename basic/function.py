#A function is a block of code that performs a particular task.

def greet():
    print("Hello, Welcome to Python")

greet()


#function with parameter

def names(name):
    print("Hello",name)

names("Atul")
names("Anshu")

#function with 2 parameters

def add(a,b):
    print("Sum: ", a+b)

add(10,20)
add(4,6)


#return function
def mul(a,b):
    return a*b

ans = mul(5,3)
print("Answer: ", ans)
print("Double: ", ans*2)

#A default parameter has a value that Python uses when you don't provide an argument.
def gree(name="Friends"):
    print("Hello: ", name)

gree()
gree("Atul")

#Practie exercise
def intro():
    print("""My name is Atul.
            I am learning Python DSA.
            My goal is to become a good problem solver.""")

intro()

#Create a function that accepts a number and prints its square.

def sq(a):
    print(a*a)

sq(2)

#Create a function that accepts two numbers and returns their sum.
def ad(a,b):
    return a+b

ans = ad(3,5)
print(ans)

#Create a function that checks whether a number is even or odd

def eve(a):
    if a%2==0:
        print("Even Number")
    else:
        print("Odd Number")
    
ans = eve(3)

#Create a function that accepts a number and returns its factorial.

def fact(a):
    fac = 1
    while a >=1:
        fac = a*fac
        a = a-1
    
    return fac

ans = fact(5)
print(ans)