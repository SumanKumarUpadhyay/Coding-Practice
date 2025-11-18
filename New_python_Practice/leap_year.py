# check year is leap year or not 
# for leap year number is div by 4 and not 100 
# 2) number shuld be divisible by 400

def is_leap_year(year):
    if (year%4==0 & year%100!=0)or(year%400==0):
        return True

year = int(input("enter a year  :"))
if is_leap_year(year):
    print("yes it is a leap year")
else:
    print("not a leap year")

