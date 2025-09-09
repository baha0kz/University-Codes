import random
import math
import time
import os


# animals = ["cat", "dog", "fish"]
# for x in animals:
#     print(x)
    

# values = [32, 54, 67.5, 29, 35, 80, 115, 44.5, 100, 65]
# values[5]=87
# values = [4]
# #this will call on the second to last value
# values[-2]

# friends = ["Harry", "Emily", "Bob", "Cari"]
# friends.insert(1, "Cindy")
# #inserted at a specific position in the list.
# friends.pop(1)
# #removes at a specific position in the list
# if "Cindy" in friends :
#     print("She's a friend")
# friends = ["Harry", "Emily", "Bob", "Cari", "Emily"]
# n = friends.index("Emily") # Sets n to 1
# #This method yields the index of the first match

# values = []
# for i in range(10):
#     values.append(random.randint(0, 100))
    
# print(values)

# values = []
# for i in range(10):
#     numbers = random.randint(0, 1000)
#     values.append(numbers)
    
# result =[]
# for numbers in values:
#     if numbers > 100:
#         result.append(numbers)

# result.sort()
# print(values)
# print(result)


#--------------List Slicing-----------
# temperatures = [18, 21, 24, 33, 39, 40, 39, 36, 30, 22, 18]
# thirdQuarter = temperatures[6 : 9] # 6, 7, 8
# temperatures[ : 6] # 0, 1, 2, 3, 4, 5
# temperatures[6 : ] # 6, 7, 8, 9, 10, 11


words = ["hello", "my", "name", "is", "Baha"]
i = 0
while i < len(words):
    check = words[i]
    if len(check) < 4:
        words.pop(i)
    else:
        i = i + 1
print(words)

# values = []
# userinput = input("Enter a values (q to quit): ")
# while userinput != "q" and userinput != "Q":
#     values.append(int(userinput))
#     userinput = input("Enter a values (q to quit): ")
# print (values)

# word1 = input("Enter a word: ")
# word2 = input("Enter a word: ")
# word1 = word1.lower()
# word2 = word2.lower() 
# #checks if words are anagrams
# if sorted(word1) == sorted(word2):
#     print("These words are anagrams")
# else:
#     print("These words are not anagrams")



# Function definition
# def readDate() :
#     print("Enter a date:")
#     month = int(input(" month: "))
#     day = int(input(" day: "))
#     year = int(input(" year: "))
#     return (month, day, year) # Returns a tuple.
# # Function call: assign entire value to a tuple
# date = readDate()
# print(date)

# # Function call: use tuple assignment:
# (month, day, year) = readDate()
# print((month, day, year))
