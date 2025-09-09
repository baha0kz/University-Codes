#Initialise count to 0
count = 0
#Define the function
def increment_count():
    #Call the global variable and add 1 to it
    global count
    count += 1
#Run the function 3 times
increment_count()
increment_count()
increment_count()
#Print the result
print("The function runs", count , "times")