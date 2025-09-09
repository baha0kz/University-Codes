
#ACCESSING INDIVIDUAL CHARACTERS IN STRING

# var = "Happy Halloween!"
# for char in var:
#     print(char, end = "*")

# lst = []
# var = "Hello November!"
# for char in var:
#     lst.append(char)
# print(lst)


# string = "HasdadTasdaTasdT"
# counter = 0
# for char in string:
#     if char == "T" or char == "t":
#         counter += 1
# print(counter)



# str1 = "Hello"
# print(str1[0])
# str1[0] = 1 #TypeError: "str' object does not support item assignment


# sentence = "Python Is Fun"
# first_5_letters = sentence [0:5]
# print(first_5_letters)

# letters_2_thru_4 = sentence [1:4]
# print(letters_2_thru_4)

# letter_5_to_end = sentence [4:]
# print(letter_5_to_end)

# last_3_letters = sentence [-3:]
# print(last_3_letters)

# first_3_letters = sentence [:3]
# print(first_3_letters)
# three_letters_before_last = sentence [-4:-1]
# print (three_letters_before_last)
# copy_of_string = sentence [:]
# print(copy_of_string)



# #TESTING, SEARCHING, AND MANIPULATING STRINGS

# sentence = "Hello World!"
# counter = 0
# for c in sentence:
#     if c== 'e':
#         counter += 1
#     else:
#         "Not found"
# print('There is(are) ', counter, ' \'e\' in: ', '\'', sentence, '\'', sep='')

# string = "Hello Python!"
# substring = "Python"

# if substring in string:
#     print("Your substring was found!")


#STRING METHODS

# sentence = " Hello World 123! "
# print(sentence.lower())
# print(sentence.upper())
# print(sentence.lstrip())
# print(sentence.rstrip())
# print(sentence.strip())

# sentence = 'Hello Hello'
# print(sentence.lstrip('H'))
# print(sentence.rstrip('o'))
# print(sentence.strip('H'))

# sentence = 'Hello Hello'
# print(sentence.startswith('Hel'))
# print(sentence.endswith('LLO'))
# print(sentence.endswith('llo'))


# str1 = "I love programming!"
# str2 = "prog"
# print(str1.find(str2)) #finds index of where prog starts in str1
# print(str1.find(str2, 12))
# print(str1. find(str2, 3, 9)) #3rd letter in str2 and 9th letter in str1
# print(str1. find(str2, 3, 12))

# print(str1.replace("love", "hate"))


# #EXERCISE 4 ANAGRAM

# str1 = input("Enter a string: ")
# str2 = input("Enter another string: ")
# if sorted(str1) == sorted(str2):
#     print("These strings are anagrams")
# else:
#     print("These strings are not anagrams")

#REPITITION OPERATOR
# str = "z"
# for count in range(1, 10):
#     print(str * count)
# for count in range(10, 0, -1):
#     print(str * count)


#EXERCISE 6

date = input("Enter a date: ")
date_list = date.split("/")
print(date_list)

print('Month: ', date_list[0])
print('Day: ', date_list[1])
print('Year: ', date_list[2])


#JOIN METHOD

list1 = ['1', '2', "3", '4']
str1 = ' '
print(str1.join(list1))
tup1 = ('1','2','3','4')
print(str1.join(tup1))

str2 = "ABCD"
str3 = '$#@%'

print(str2. join(str3))
print(str3. join(str2))