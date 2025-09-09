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