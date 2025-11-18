a = int(input("Enter first number: "))
b = int(input("Enter second number: "))

while b!=0:
    a,b = b , b%a

gcd = a
lcm = (a * b) // gcd

print("The LCM of given numbers is:", lcm)
