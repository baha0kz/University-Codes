#Statement of Commitment to Academic Integrity
#As a member of the Ontario Tech University community, I share our community’s commitment to
#the highest standards of academic integrity and excellence in all dimensions of our work. I,
#therefore, promise that I will not lie, cheat, or use any unauthorized aids or assistance to complete
#any of my essays, assignments, and exams. I further promise that I will not offer any unauthorized
#assistance to any of my fellow students, and I promise that I will not ask any of my fellow students
#for unauthorized assistance. I promise that the work I submit is my own and that where I have
#drawn on the work of others, I have included proper attribution for my sources.

#Baha Imran and 100976804


#Question 3 (15 marks)

TotalCost = 0
while True:
    Title = input("Enter the title of the book:")
    PricePerDay = input("Enter the price per day:")
    while float(PricePerDay) < 0 or not PricePerDay.isdigit():
        print("Price per day must be a number greater than 0. Please try again.")
        PricePerDay = input("Enter the price per day:")
    
    DaysBorrowed = input("Enter the number of days borrowed:")
    while float(DaysBorrowed) < 0 or not DaysBorrowed.isdigit():
        print("Number of days borrowed must be a number greater than 0. Please try again.")
        DaysBorrowed = input("Enter the number of days borrowed:")

    BorrowingCost = PricePerDay * DaysBorrowed

    print("Book:", Title +", Cost: $", BorrowingCost)
    TotalCost += BorrowingCost

    user_input = input("Do you want to calculate another book? (yes/no): ")
    if user_input.lower() != "yes":
        print("Total Cost of Borrowing: $", TotalCost)
        break