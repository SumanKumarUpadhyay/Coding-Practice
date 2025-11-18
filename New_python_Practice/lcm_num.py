import math

a = int(input("Enter first number: "))
b = int(input("Enter second number: "))

lcm = (a * b) // math.gcd(a, b)

print("The LCM of given numbers is:", lcm)


# 2nd method 
# Find LCM of two numbers
a = int(input("Enter first number: "))
b = int(input("Enter second number: "))

while b!=0:
    a,b = b , a%b

gcd = a
lcm = (a * b) // gcd

print("The LCM of given numbers is:", lcm)
