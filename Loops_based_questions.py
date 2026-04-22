# Loops based questions start here 

# 1) While loop

# Print numbers from 1 to 10
i = 1
while i<=10:
    print(i)
    i +=1

# Print even numbers from 1 to 20
i = 1
while i<=20:
    if i%2==0:
        print(i)
    i +=1

# Calculate the sum of first n natural numbers
n = int(input("Enter a number:"))
sum = 0
i = 1
while i<=n:
    sum += i
    i +=1
print("Sum of first", n, "natural numbers is:", sum)


# Print numbers divisible by 3 from 1 to 30
i =1
while i<=30:
    if i%3==0:
        print(i)
    i +=1

# Find factorial of a number (basic)
num = int(input("Enter a number:"))
fact = 1
i = 1
while i<=num:
    fact *=i
    i +=1
print("Factorial of num is :", fact)


# For loops 
# Print numbers from 1 to 10
for i in range(1,11):
    print(i)

# Print even numbers from 1 to 20
for i in range(1,21):
    if i%2==0:
        print(i)

# Print numbers from 10 to 1 (reverse)
for i in range(10,0,-1):
    print(i)

# Calculate the sum of first n natural numbers
n = int(input("Enter a number:"))
sum = 0
for i in range(1,n+1):
    sum += i
print("Sum of first", n, "natural numbers is:", sum)


# Print odd numbers from 1 to 15
for i in range(1,16):
    if i%2!=0:
        print(i)

# Find factorial of a number (basic)
num = int(input("Enter a number:"))
fact = 1
for i in range(1,num+1):
    fact *=i
print("Factorial of num is :", fact)


# Print squares of numbers from 1 to 5
for i in range(1,6):
    print(i**2)


# take example use break function
# Print numbers from 1 to 10, but stop if number is greater than 5
for i in range(1,11):
    print(i)
    if i==5:
        break
