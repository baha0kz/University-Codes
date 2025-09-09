#Baha Imran
#100976804


#Input (prompt the user for the operation and two numbers)
operation = input("Enter the operation (add or +, subtract or -, multiply or *, divide or /):")
num1 = float(input("Enter the first number:"))
num2 = float(input("Enter the second number:"))


#Output (the program reads the string (operation) that the user enters, performs the operation accordingly)
#After reading the opperation string and running the correct statement, the program ends by printing the result
if operation == "add" or operation == "+":
    print("The result is:", num1 + num2)
elif operation == "subtract" or operation == "-":
    print("The result is:", num1 - num2)
elif operation == "multiply" or operation == "*":
    print("The result is:", num1 * num2)
elif operation == "divide" or operation == "/":
    print("The result is:", num1 / num2)
else :
    print("Invalid operation")
# if the program doesnt see a valid operation inputted by the user, it will print "Invalid operation"

#######################################################################################################

#Baha Imran
#100976804

#Input (prompt the user for the three numbers)
firstnum = float(input("Enter the first number:"))
secondnum = float(input("Enter the second number:"))
thirdnum = float(input("Enter the third number:"))

#Process (find the maximum and minimum numbers by using the max and min functions)
maxnum = max(firstnum, secondnum, thirdnum)
minnum = min(firstnum, secondnum, thirdnum)

#Output (print the maximum and minimum numbers)
print("The maximum number is:", maxnum)
print("The minimum number is:", minnum)

#Check if all three numbers are the same and print the result
if firstnum == secondnum == thirdnum:
    print("All three numbers are the same.")
else: 
    print("The numbers are not all the same.")
    #if it doesnt go into the first if statement then the only other option is that the numbers are not all the same

#######################################################################################################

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

#######################################################################################################

#Baha Imran
#100976804

#Input (Prompt the user for a number representing the temperature in celcius )
temp = float(input("Enter the temperature in Celsius:"))

#Output (Prints the temperature in Celcius that the user inputted)
print("The temperature in Celsius:", temp,"°C")

#Process 
if temp < 0:
    print("Freezing cold")
    #if the users temperature is less than 0, print the appropriate statement
elif 0 <= temp <= 15 :
    print("Cold")
    #if the users temperature is greater than or equal to 0 and less than and equal to 15, print the appropriate statement
elif 15 < temp <= 30 :
    print("Warm")
    #if the users temperature is greater than 15 and less than or equal to 30, print the appropriate statement
elif temp > 30:
    print("Hot")
    #if the users temperature is greater than 30, print the appropriate statement