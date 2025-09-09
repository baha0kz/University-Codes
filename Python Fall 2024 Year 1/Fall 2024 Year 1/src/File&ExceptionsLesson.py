import os

# #GETTING PYTHON FILE DESTINATION

# print("start")#ignore this
# print(os.getcwd())
# print("end")#ignore this

# #WRITING TO A FILE OR APPENDING TO A FILE

# f = open("test.txt", "w")
# f.write("Hello")
# f.close()


# #READING FROM A FILE
# f = open("test.txt", "r")
# print(f.read())
# f.close()






# #ZeroDivisionError
# x = 5/0

# #Exceptions
# try:
#     print(x)
# except:
#     print("Variable x is not defined")


# try:
#     x = int (input ("Enter a number: "))
#     y = int (input ("Enter another number: "))
#     print ("x/y = ", x/y)
#     print ("x*y = ", x*y)
# except ValueError:
#     print ("Invalid value is entered")
# except ZeroDivisionError:
#     print ("Cannot divide by Zero")
# except:
#     print("Something went wrong")


#DISPLAYING AN EXCEPTIONS DEFAULT ERROR MESSAGE
# x = 5
# y = 0
# try:
#     z = x/y
# except ZeroDivisionError as e:
#     z = 0
#     print(z)


#THE ELSE CLAUSE
try:
    f = open("list.txt", "r")
    f.read ()
except FileNotFoundError:
    print("Error: can\'t find file or read data")
else:
    print("Read content in the file successfully")
    f.close()