#Baha Imran
#100976804
#Question 4

adults = int(input("Enter the number of adults: "))
teenagers = int(input("Enter the number of teenagers: "))
children = int(input("Enter the number of children: "))

def calc_total_income(adults, teenagers, children):
    adults *= 30
    teenagers *= 20
    children *= 10
    return adults + teenagers + children

print("The total income is: $" + str(calc_total_income(adults, teenagers, children)))