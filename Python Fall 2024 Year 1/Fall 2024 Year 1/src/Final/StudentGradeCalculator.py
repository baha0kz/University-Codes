#Baha Imran
#100976804

#Question 4 (15 marks)

Lab = int(input("Enter lab marks: "))
LabTotal = (Lab/20)*.1
Assignment = int(input("Enter assignment marks: "))
AssignmentTotal = (Assignment/30)*.2 
Midterm = int(input("Enter midterm marks: "))
MidtermTotal = (Midterm/50)*.3
Final = int(input("Enter final marks: "))
FinalTotal = (Final/100)*.4



Total = LabTotal + AssignmentTotal + MidtermTotal + FinalTotal
Total = Total * 100
Total = round(Total, 2)
print("Overall Percentage: " + str(Total))

if  85 <= Total <= 100:
    print("Grade: A")
elif 70 <= Total <= 84:
    print("Grade: B")
elif 55 <= Total <= 69:
    print("Grade: C")
elif 40 <= Total <= 54:
    print("Grade: D")
elif Total < 40:
    print("Grade: F")