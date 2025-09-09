#Baha Imran
#100976804

#Question 6 (15 marks)

string = input("Enter a string: ")
string = string.lower()
string = string.replace(" ", "")

if string == string[::-1]:
    print("The string can be rearranged to form a palindrome.")
else:
    print("The string cannot be rearranged to form a palindrome.")