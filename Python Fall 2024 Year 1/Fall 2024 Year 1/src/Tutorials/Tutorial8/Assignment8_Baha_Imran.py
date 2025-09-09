# Baha Imran
# 100976804

def getStringInfo(*args): #multiple arguments
    for string in args:
        print('{:25}'.format('# of words') + "- " + str(len(string.split())))
        print('{:25}'.format('# of Chars') + "- " + str(len(string)))
        print('{:25}'.format('# of Chars (Excl. w/s)') + "- " + str(len(string.replace(" ", ""))))
        count =0
        for c in string:
            if (c.isalpha()):
                count+=1
        print('{:25}'.format('# of letters') + "- " + str(count))
        count =0
        for c in string:
            if (c.isdigit()):
                count+=1
        print('{:25}'.format('# of numbers') + "- " + str(count))
        count =0
        string2 = string.replace(" ", "")
        for c in string2:
            if not c.isalpha() and not c.isdigit():
                count+=1
        print('{:25}'.format('# of punctuations') + "- " + str(count))
        print('{:25}'.format('Is number') + "- " + (str(string.isdigit())))
        count =0
        for c in string:
            if (c.isupper()):
                count+=1
        print('{:25}'.format('# of Upercase Chars') + "- " + str(count))
        count =0
        for c in string:
            if (c.islower()):
                count+=1
        print('{:25}'.format('# of Lowercase Chars') + "- " + str(count))

        print('{:25}'.format('Upercase') + "- " + string.upper())
        print('{:25}'.format('Lowercase') + "- " + string.lower())
        print('{:25}'.format('Reversed Case') + "- " + string.swapcase())
        print('{:25}'.format('No Spaces') + "- " + string.replace(" ", ""))
        print('{:25}'.format('Title') + "- " + string.title())
        print('{:25}'.format('Reversed') + "- " + string[::-1])
        print("=" * 50)

getStringInfo("HeLlO wOrLd!!11", "Did you hear about the one-eyed one-horned Flying Purple People Eater?")
