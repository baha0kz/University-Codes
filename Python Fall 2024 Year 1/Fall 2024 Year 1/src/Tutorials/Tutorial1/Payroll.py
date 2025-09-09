#Baha Imran
#100976804

Employee = input("Enter the name of the employee:")
Hrs = float(input("Enter the number of hours worked in a week:"))
Rate = float(input("Enter the hourly rate:"))
FTWHR = float(input("Enter the federal tax withholding rate:"))
STWHR = float(input("Enter the state tax withholding rate:"))

GrossPay = Hrs * Rate
FTWH = GrossPay * FTWHR
STWH = GrossPay * STWHR
TotalTaxes = FTWH + STWH
NetPay = GrossPay - TotalTaxes
round(NetPay, 2)
round(TotalTaxes, 2)
round(GrossPay, 2)
round(FTWH, 2)
round(STWH, 2)
print("--------------------\n")
print("Employee Name:", Employee)
print("Hours Worked:", Hrs)
print("Pay Rate: $",Rate)
print("Gross Pay: $",GrossPay)
print("Deductions:")
print(" Federal Withholding (",(FTWHR)*100,"%):", FTWH)
print(" State Withholding (",(STWHR)*100,"%):", STWH)
print(" Total Deduction:", TotalTaxes)
print("Net Pay:", NetPay)
