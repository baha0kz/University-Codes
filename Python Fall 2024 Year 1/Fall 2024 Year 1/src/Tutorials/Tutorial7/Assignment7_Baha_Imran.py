#Sets.py
#Baha Imran
#100976804

def checkvowelsConsonants(sentence):
    vowels_set = {'A', 'E', 'I', 'O', 'U', 'a', 'e', 'i', 'o', 'u'}
    
    vowels_count = 0
    consonants_count = 0
    
    for char in sentence:
        if char.isalpha():
            if char in vowels_set:
                vowels_count += 1
            else:
                consonants_count += 1

    return vowels_count, consonants_count

while True:
    sentence = input("Enter a sentence: ")

    if not (sentence.replace(" ", "").isalpha()):
        break
    else:
        print("Invalid sentence. Must contain a special character.")

sentence_list = list(sentence)

while True:
    print("\nChoose an option:")
    print("1. Print the number of vowels and consonants")
    print("2. Exit the program")

    choice = input("Enter your choice (1 or 2): ")

    if choice == '1':
        vowels_count, consonants_count = checkvowelsConsonants(sentence_list)
        print("\nThe number of vowels is", vowels_count, "and consonants is", consonants_count)
        print("Press enter to continue...")
        input()
    
    elif choice == '2':
        print("Exiting the program.")
        break

    else:
        print("Invalid choice. Please select 1 or 2.")

