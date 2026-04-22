# Function baes questions 
# 1) Function to print numbers from 1 to n
def print_numbers(n):
    for i in range(1,n+1):
        print(i)
n = int(input("Enter a number:"))
print_numbers(n)

# 2) Function to calculate the sum of first n natural numbers
def sum_natural_numbers(n):
    sum = 0
    for i in range(1,n+1):
        sum += i
    return sum
n = int(input("Enter a number:"))
result = sum_natural_numbers(n)
print("Sum of first", n, "natural numbers is:", result)

# 3) Function to find factorial of a number
def factorial(num):
    fact = 1
    for i in range(1,num+1):
        fact *= i
    return fact
num = int(input("Enter a number:"))
result = factorial(num)
print("Factorial of", num, "is:", result)

# 4) Function to print even numbers from 1 to n
def print_even_numbers(n):
    for i in range(1,n+1):
        if i%2==0:
            print(i)
n = int(input("Enter a number:"))
print_even_numbers(n)

# 5) Function to print numbers divisible by 3 from 1 to n
def print_divisible_by_3(n):
    for i in range(1,n+1):
        if i%3==0:
            print(i)
n = int(input("Enter a number:"))
print_divisible_by_3(n)

# 6) Function to print numbers from n to 1 (reverse)
def print_reverse(n):
    for i in range(n,0,-1):
        print(i)
n = int(input("Enter a number:"))
print_reverse(n)

# 7) Function to check if a number is prime
def is_prime(num):
    if num <= 1:
        return False
    for i in range(2, int(num**0.5)+1):
        if num % i == 0:
            return False
    return True
num = int(input("Enter a number:"))
if is_prime(num):
    print(num, "is a prime number.")

else:
    print(num, "is not a prime number.")



# Write a Python function to print “Hello World”.
def print_hello_world():
    print("Hello World")

print_hello_world()


# Write a Python function to add two numbers and return the result.
def add_numbers(a, b):
    return a + b
num1 = float(input("Enter first number:"))
num2 = float(input("Enter second number:"))
result = add_numbers(num1, num2)
print("The sum of", num1, "and", num2, "is:", result)

# Write a function to check whether a number is even or odd.
def check_even_odd(num):
    if num % 2 == 0:
        print("Even number")
    else:
        print("Odd number")

check_even_odd(10)

# Write a function to find the square of a number.
def square(n):
    print("Square:", n**3)

square(4)


# Write a function to find the largest of two numbers

def largest(a, b):
    if a > b:
        print("Largest number is:", a)
    else:
        print("Largest number is:", b)

largest(8, 5)

# Write a function to return the cube of a number.
def cube(n):
    return n ** 3

result = cube(3)
print("Cube:", result)