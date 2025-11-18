# to find the factorial 
def num_factorial(number):
    fact = 1
    for i in range(1,number+1):
        fact = fact*i
    return fact

num = int(input("enter a number:"))
factorial = num_factorial(num)
print(factorial)


# 2 nd method to find factorial 
num = int(input("enter a number :"))
fact = 1
for i in range (1,num+1):
    fact = fact*i
print("The factorial of the given number is :",fact)