#Baha Imran
#100976804

import os

def main():
    file = open("inp_file.txt", "w")
    file.write("Python is an interpreted, high-level, and general-purpose programming language.")
    file.close()

    Inputfile = input("Enter the input file: ")
    Outputfile = input("Enter the output file: ")

    print("\nDisplaying the contents of the input file...\n")

    file_in = open(Inputfile, "r")
    print(file_in.read())
    file_in.close()
    try:
        file_out = open(Outputfile, "r")
        print(file_out.read())
        file_out.close()
    except:
        print("\n" + Outputfile + " does not exist!!\n")

    file_in = open(Inputfile, "r")
    file_out = open(Outputfile, "w")
    #copy contents of input file to output file
    file_out.write(file_in.read())
    file_in.close()
    file_out.close()
    
    print("\n##################After copy from input to output file##################")
    file_out = open(Outputfile, "r")
    lines = len(file_out.readlines())
    file_out.close()
    file_out = open(Outputfile, "r")
    chars = len(file_out.read())
    file_out.close()
    print("\n" + str(lines) + " line and " + str(chars) + " chars have been copied to the output file\n")

    file_out = open(Outputfile, "a")
    file_out.write("\nIt was created by Guido van Rossum and first released in 1991.")
    file_out.close()

    print("\n##################After append to the output file##################")

    file_out = open(Outputfile, "r")

    lines = file_out.readlines()
    print("\nUpdated count of lines in the output file is: " + str(len(lines)))
    file_out.close()
    
    file_out = open(Outputfile, "r")
    chars = file_out.read()
    print("\nUpdated count of characters in the output file is: " + str(len(chars)))

    file_out.close()

    print("\n\nDisplaying the contents of the output file...\n")

    file_out = open(Outputfile, "r")
    print(file_out.read())
    file_out.close()
main()
