#Input (prompt the user for the number)
Number = int(input("Enter a positive number greater than 0:"))

#Checks if the number is greater than 0 (positive & not 0)
while Number <= 0:
    Number = int(input("Invalid input. Please enter a positive number greater than 0:"))


#Defines a function that takes in a number and returns the sum of all numbers from 1 to that number
def SumofNumbers(Number):
    Sum = 0
    for i in range(1, Number + 1):
        #Calculates the sum of all numbers from 1 to that number
        Sum = Sum + i
        #Adds the current number to the sum each time the loop runs
    return Sum

Sum = SumofNumbers(Number)
#Calls the function and prints the result
print("The sum of all numbers from 1 to", Number, "is:", Sum)