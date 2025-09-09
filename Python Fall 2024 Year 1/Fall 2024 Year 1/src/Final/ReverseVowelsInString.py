#Baha Imran
#100976804

#Question 8 (10 marks)

string = input("Enter a string: ")

vowels = "aeiou"
vowels_reversed = "".join(reversed(vowels))

string_reversed = ""
for char in string:
    if char in vowels:
        string_reversed += vowels_reversed[vowels.index(char)]
    else:
        string_reversed += char

print("Reversed Vowels:", string_reversed)