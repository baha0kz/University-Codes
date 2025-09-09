#Baha Imran
#100976804

#Input (prompt the user for the two numbers)
firstnum = float(input("Enter the first number:"))
secondnum = float(input("Enter the second number:"))

#Process
if firstnum > 0 and secondnum > 0:
    print("Both are positive.")
    #Checks if both numbers are greater than 0 to determine if both are positive
elif (firstnum < 0 or secondnum < 0):
    print("One or both are negative.")
    #Checks if each number is less than 0 to determine if both or one are/is negative
elif firstnum == 0 or secondnum == 0:
    print("One or both are zero.")
    #Checks if each number is equal to 0 to determine if both or one are/is zero