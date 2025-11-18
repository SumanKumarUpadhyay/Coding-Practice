# create pyramid
n = int(input("Enter the number of rows:"))
for i in range (n):
    for j in range(i,n):
        print(' ',end='')
    

    for j in range (0,i+1):
        print('*',end='')
    
    for j in range(0,i):
        print('*',end='')
    
    print()

