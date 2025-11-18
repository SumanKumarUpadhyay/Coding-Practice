#Sum of Digits of a Number
num = int(input("enter a number :"))
str_num = str(num)
sum_digits = 0

for digits in str_num:
    sum_digits = sum_digits+int(digits)
print("The sum of the digits of given number is :",sum_digits)