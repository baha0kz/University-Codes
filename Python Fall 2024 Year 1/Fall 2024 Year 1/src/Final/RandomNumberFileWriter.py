#Baha Imran
#100976804

#Question 5 (15 marks)

import random

#[Random Number File Writer] Write a program that generates a list of random numbers and writes them to a file.

FileName = input("Enter the file name: ")
RandomNumberAmount = input("Enter the number of random numbers to generate:")

f = open(FileName, "w")
for i in range(int(RandomNumberAmount)):
    f.write(str(random.randint(1, 100)) + "\n")
f.close
print(str(RandomNumberAmount) + " random numbers have been written to " + FileName)