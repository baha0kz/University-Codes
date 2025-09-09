#Baha Imran
#100976804

#Question 10 (10 marks)

numbers = []

while True :
    
    usernumbers = input("Enter a number for the list (type -1 to stop):")
    numbers.append(usernumbers)
    
    if usernumbers == "-1":
        numbers.remove("-1")
        break

print("Original List: ", numbers)

def swap_min_max(numbers):
    smallest = min(numbers)
    largest = max(numbers)
    numbers[numbers.index(smallest)] = int(largest)
    numbers[numbers.index(largest)] =  int(smallest)
    return numbers

print("Modified List: ", swap_min_max(numbers))