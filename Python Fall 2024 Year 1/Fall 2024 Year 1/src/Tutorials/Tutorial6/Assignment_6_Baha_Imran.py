#Baha Imran
#100976804

#initialize list
#Define a function that checks if the number is even or odd
def CheckEvenOdd(mylist):
    Odd = []
    Even = []

    for num in mylist:
        if num % 2 == 0:
            Even.append(num)
        else:
            Odd.append(num)
    return Even, Odd
#Define a function that calculates the average of even and odd numbers
def CalculateAverage(mylist):
    CheckEvenOdd(mylist)
    Even, Odd = CheckEvenOdd(mylist)
#calculate average of even numbers without sum function
    
    evensum = 0
    for num in Even:
        evensum += num
    avgeven = evensum / len(Even)
#calculate average of odd numbers without sum function
    oddsum = 0
    for num in Odd:
        oddsum += num
    avgodd = oddsum / len(Odd)
    
    return avgeven, avgodd
#print results of CalculateAverage function
def PrintResults(avgeven, avgodd):
    print("Average of even numbers: ", avgeven)
    print("Average of odd numbers: ", avgodd)
#Define a function that calculates the numbers in the list to the power of their index
def CalculatePow(mylist):
    #calculate the numbers in the list to the power of their index and return the result in the list.
    
    i = 0
    while i < len(mylist):
        mylist[i] = pow(mylist[i], (i + 1))
        i += 1
    return mylist




while True:
    mylist = []
    #Infinite loop that asks user to enter a number till they enter -1
    while True:
        num = int(input("Enter a number: "))
        if num == -1:
            break
        #adds each number to the list
        mylist.append(num)
    avgeven, avgodd = CalculateAverage(mylist)
    PrintResults(avgeven, avgodd)
    print("The new list of numbers to the power of their index: ", CalculatePow(mylist))
    if input("Would you like to do it again? (y/n):") == "n":
        break
