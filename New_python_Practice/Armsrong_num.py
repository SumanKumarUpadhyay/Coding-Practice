# Check if a number is an Armstrong number
num = int(input("Enter a number: "))
str_num = str(num)
power = len(str_num)

sum_digits = 0
for digit in str_num:
    sum_digits += int(digit) ** power

if sum_digits == num:
    print("It is an Armstrong number")
else:
    print("Not an Armstrong number")
