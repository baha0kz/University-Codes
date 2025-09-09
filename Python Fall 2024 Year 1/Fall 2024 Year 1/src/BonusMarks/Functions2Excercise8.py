Sentance = input("Enter a sentance: ")

def wordcount(Sentance):
    while charAt(Sentance, 0) == " ":
        Sentance = Sentance[1:]
    while charAt(Sentance, len(Sentance) - 1) == " ":
        Sentance = Sentance[0:len(Sentance) - 1]
    count = 0
    for i in range(0, len(Sentance)):
        if charAt(Sentance, i) == " ":
            count += 1
    count += 1
    return count
print(wordcount(Sentance))