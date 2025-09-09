Number = int(input("Enter a number:"))
if Number % 2 == 0 and Number % 3 == 0:
    print("The number is divisible by 2 and 3")
elif Number % 2 == 0 or Number % 3 == 0:
    print("The number is divisible by 2 or 3")
elif (num % 2 == 0 and num % 3 != 0) or (num % 2 != 0 and num % 3 == 0):
    print("The number is divisible by 2 or 3 but not both")