# pallindrome check means after reverse it is same or not
def is_pallindrome(str):
    if str==str[::-1]:
        return True
    return False

str=input("Enter a string :")
if is_pallindrome(str):
    print("yes it pallindrom")
else:
    print("it is not pallindrome")