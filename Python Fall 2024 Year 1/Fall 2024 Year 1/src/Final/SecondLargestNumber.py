#Baha Imran
#100976804

#Question 11 (10 marks)
numbers = []

while True :
    
    usernumbers = input("Enter a number for the list (type -1 to stop):")
    numbers.append(usernumbers)
    
    if usernumbers == "-1":
        numbers.remove("-1")
        break
def find_second_largest(numbers):
    largest = max(numbers)
    second_largest = None
    for num in numbers:
        if num != largest and (second_largest is None or num > second_largest):
            second_largest = num
    return second_largest

print ("Second Largest Number:", find_second_largest(numbers))