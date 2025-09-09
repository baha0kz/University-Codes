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