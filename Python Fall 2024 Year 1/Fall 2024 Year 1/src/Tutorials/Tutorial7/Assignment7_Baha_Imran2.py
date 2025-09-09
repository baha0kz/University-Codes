#Dictionary.py
#Baha Imran
#100976804

def main():
    keywordsList = ["and", "del", "global", "while", "for", "in", "else", "print", "return", "import", "if", "elif", "break", "continue", "if", "while", "print", "for", "return", "global", "else"]
    dictionary = {}
    
    for keyword in keywordsList:
        if keyword in dictionary:
            dictionary[keyword] += 1
        else:
            dictionary[keyword] = 1
    
    sorted_dictionary = dict(sorted(dictionary.items(), key=lambda item: item[1], reverse=True))
    
    print("Keyword_name".ljust(15), "Count")
    print()    
    for keyword, count in sorted_dictionary.items():
        print(keyword.ljust(15), str(count))

main()
