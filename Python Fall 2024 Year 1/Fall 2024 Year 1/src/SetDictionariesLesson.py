#Baha Imran
100976804

# # set of integers
# my_set = 11, 2, 33
# print (my_set)
# # set of mixed datatypes
# your_set = {1.0, "Hello", (1, 2, 3)}
# print(your_set)






# # initiolize a with f
# a = 1
# # check data type of a
# # Output: ‹class 'dict'>
# print (type(a))
# # initialize a with set()
# a = set()
# # check data type of a
# # Output: ‹class 'set'›
# print(type(a))




# #SET DIFFERENCE

# # initialize A and B
# A = {1, 2, 3, 4, 5} 
# B = {4, 5, 6, 7, 8}
# # use - operator on A
# # Output: {1, 2, 3}
# print(A - B)

# # initialize A and B
# А = {1, 2, 3, 4, 5}
# В = {4, 5, 6, 7, 8}
# # use difference function on A
# print(A. difference(B))
# # use - operator on B
# print(B - A)
# # use difference function on B
# print(B. difference(A))




# #SET SYMMETRIC DIFFERENCE

# # initialize A and B
# A = {1, 2, 3, 4, 5} 
# B = 44, 5, 6, 7, 8}
# # use ^ operator
# # Output: {1, 2, 3, 6, 7, 8}
# print(A ^ B)

# # initiolize A and B
# A = 11, 2, 3, 4, 5} 
# B = 14, 5, 6, 7, 8}
# # use symmetric difference function on A
# print(A. symmetric_difference(B))
# # use symmetric_difference function on B
# print(B. symmetric_difference(A))

# #SET MEMBERSHIP TEST

# # initialize my_set
# my_set = set("apple")
# # check if 'a' is present
# # Output: True
# print('a' in my_set)
# # check if 'p' is not present
# # Output: False
# print('p' not in my_set)


# #SUBSET & SUPERSET

# small_set = set ("abc");

# big_set = set("abcdef")

# print (small_set) 
# print (big_set)
# print()
# print (small_set <= big_set) 
# print (big_set >= small_set)

# #PYTHON DICTIONARY
# # empty dictionary
# my_dict = {}
# # dictionary with integer keys
# my_dict = {1: 'apple', 2: 'ball'}
# # dictionary with mixed keys
# my_dict = {'name': 'John', 1: [2, 4, 3]}
# # using dict()
# my_dict = dict({1:'apple', 2: 'ball'})


# #ACCESSING DICTIONARY ELEMENTS
# my_dictionary = 0
# my_dictionary['bill'] = 25
# print(my_dictionary['bill'])

# my_dict = {'name': 'Jack', 'age': 26}
# # Output: Jack
# print(my_dict['name'])
# # Output: 26
# print(my_dict.get('age'))
# # Trying to access keys which doesn't exist throws error
# # my_dict.get('address")
# # my_dict['address']






#DELETE OR REMOVE ELEMENTS
# create a dictionary
squares = {1:1, 2:4, 3:9, 4:16, 5:25}
# remove a particular item
# Output: 16
print (squares.pop (4))
# Output: (1: 1, 2: 4, 3: 9, 5: 25}
print (squares)
# delete a particular item
del squares [5]
# Output: {1: 1, 2: 4, 3: 97
print (squares)
print ()
# remove an arbitrary item
# Output: random
print (squares.popitem())
# Output: based on the pervious result
print (squares)

# remove oll items
squares.clear()
# Output: (
print(squares)
# delete the dictionary itself
del squares
# Throws Error:
# print(squares)