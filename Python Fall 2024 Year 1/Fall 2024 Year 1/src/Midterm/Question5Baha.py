#Baha Imran
#100976804
#Question 5

def Mpayment(P, r, n):
    M = (P * r * ((1 + r) ** n))/ (((1 + r) ** n) - 1)
    return M

P = float(input("Enter the principal loan amount: "))
r = float(input("Enter the annual interest rate: "))
r /= 12
n = float(input("Enter the number of years for the morgage: "))
n *= 12
M = Mpayment(P, r, n)
print("The monthly payment is: ", M)