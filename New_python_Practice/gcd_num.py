# find the gcd of a number 
# 1 method
import math
n1=int(input("enter first number"))
n2=int(input("enter second number"))
print(math.gcd(n1,n2))

# 2nd method
n1=int(input("enter first number"))
n2=int(input("enter second number"))
while n2!=0:
    n1,n2 = n2 , n2%n1

print("the gcd of the given two numbers is :",n1)

