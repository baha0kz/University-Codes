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