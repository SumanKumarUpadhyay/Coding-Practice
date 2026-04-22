# Sqaure pattern 
n = int(input("Enter the number of rows "))
for i in range(n):
    for j in range(n):
        print("*", end = " ")
    print()
n = int(input("Enter the number of rows:"))
for i in range(n):
    for j in range(i+1):
        print("*", end=" ")
    print()

# decresing pattern
n = int(input("Enter the number of rows:"))
for i in range(n):
    for j in range(n-i):
        print("*", end=" ")
    print()