# if condition

# Write a Python program to check if a number is greater than 10.
num = int(input("Enter a numnber"))
if num >=10:
    print("Greater than 10")

# write a prohgram to check a number a  positive or negative 
if num > 0:
    print("postitive")

# Write a Python program to check if a number is even.
if num%2==0:
    print("Evenn Number")


# Write a Python program to check if a person is eligible to vote (age ≥ 18).
if num>=18:
    print("Eligible to vote")

`       `       `1`
# Write a Python program to check if a number is divisible by 5.
if num%5==0:
    print("Yes it divisible by 5")



# 2 Now if - else condition

# Check Even or Odd


# Check Greater Number (Two Numbers)
num1 = int(input("Enter first number: "))
num2 = int(input("Enter Second Number:"))
if num1>num2:
    print("num1 is greatrer")
else:
    print("num2 is greater")



# Check Eligibility to Vote



# 3) if - elif - else condition

# Check Positive, Negative, or Zero
num = int(input("Enter a number: "))
if num > 0:
    print("Positive")
elif num < 0:
    print("Negative")
else:
    print("Zero")



# Check Grade based on Marks
marks = int(input("Enter your marks: "))
if marks >= 90:
    print("Grade A")
# 80 to 89
elif marks >=80:
    print("Grade B")
# 70 to 79
elif marks >=70:
    print("Grade C")
# less than 70
else:
    print("Fail")


# Check Day Type (Weekday or Weekend)
day = input("Enter day name: ")

if day == "Saturday":
    print("Weekend")
elif day == "Sunday":
    print("Weekend")
else:
    print("Working day")
# write largest number among three number
a = int(input("Enter first number: "))
b = int(input("Enter second number: "))
c = int(input("Enter third number: "))

if a >= b and a >= c:
    print("A is largest")
elif b >= a and b >= c:
    print("B is largest")
else:
    print("C is largest")

day = input("Enter day name: ")

if day == "Saturday" or day == "Sunday":
    print("Weekend")
#elif day == "Sunday":
    #print("Weekend")
else:
    print("Working day")

year = int(input("Enter year: "))
# leap year 
if year % 4 == 0:
    print("Leap Year")
else:
    print("Not a Leap Year")



# loops based questions
# while loops questions
# 1) Print numbers from 1 to 10
i = 1
while i <= 10:
    print(i)
    i += 1

# 2 write name 10 times
i = 1
while i<=10:
    print("Suman")
    i = i+1

# 3 write cube of first 5 natural number 

i = 1
while i <= 5:
    print(i ** 3)
    i = i + 1

# 4 ) write first 20 even numbers
i = 1
count = 0
while count < 20:
    if i % 2 == 0:
        print(i)
        count += 1
    i += 1


# for loops statements
# 1) Print numbers from 1 to 10
for i in range(1, 11):
    print(i)

# 2) write name 10 times
for i in range(10):
    print("Suman")

# 3) write cube of first 5 natural number
for i in range(1, 6):
    print(i ** 3)

# 4) write first 20 even numbers
for i in range(2,21,2):
    print(i)

for i in range(3,21,3):
    print(i)

3 # print al  the elements of a list 
my_list = [ 1,2,3,5,6,9]
for i in my_list:
    print(i)