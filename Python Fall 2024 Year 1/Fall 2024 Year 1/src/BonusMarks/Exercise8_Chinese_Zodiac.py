#Exercise 8: Chinese Zodiac
Year = int(input("Enter a year: "))
if Year % 12 == 0:
    print("In " + str(Year) + " the chinese zodiac animal is Monkey")
elif Year % 12 == 1:
    print("In " + str(Year) + " the chinese zodiac animal is Rooster")
elif Year % 12 == 2:
    print("In " + str(Year) + " the chinese zodiac animal is Dog")
elif Year % 12 == 3:
    print("In " + str(Year) + " the chinese zodiac animal is Pig")
elif Year % 12 == 4:
    print("In " + str(Year) + " the chinese zodiac animal is Rat")
elif Year % 12 == 5:
    print("In " + str(Year) + " the chinese zodiac animal is Ox")
elif Year % 12 == 6:
    print("In " + str(Year) + " the chinese zodiac animal is Tiger")
elif Year % 12 == 7:
    print("In " + str(Year) + " the chinese zodiac animal is Rabbit")
elif Year % 12 == 8:
    print("In " + str(Year) + " the chinese zodiac animal is Dragon")
elif Year % 12 == 9:
    print("In " + str(Year) + " the chinese zodiac animal is Snake")
elif Year % 12 == 10:
    print("In " + str(Year) + " the chinese zodiac animal is Horse")
elif Year % 12 == 11:
    print("In " + str(Year) + " the chinese zodiac animal is Sheep")
else:
    print("Please input a proper year")