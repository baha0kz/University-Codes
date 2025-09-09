#Baha Imran
#1009769804

#######################Countdown Timer#######################
#Makes a countdown timer that starts from 10
Counter = 10
#While the counter does not reach 0, print the counter and subtract 1 from it
while Counter > 0:
  print(Counter)
  Counter = Counter - 1
#once the counter reaches 0, tell them that times up
if Counter == 0:
  print(Counter)
  print("Time's up!")

#######################OUTPUT################################

10
9
8
7
6
5
4
3
2
1
0
Time's up!

#######################Secret Number########################
import random
#Generate Random Number between 1 and 50, & assign it to the secret number
SecretNumber = random.randint(1,50) 


#Ask user to guess the secret number
UserGuess = int(input("Guess a number between 1 and 50:"))

#Checks if the user's guess is correct
while UserGuess != SecretNumber:
  #if its not in the range of 1 to 50, tell them its invalid
  if UserGuess > 50 or UserGuess < 1:
    print("Please enter a valid number between 1 and 50")
  #if the users guess is higher than the secret number, tell them its too high
  elif UserGuess > SecretNumber:
    print("Too high! Try again.")
  #if the users guess is lower than the secret number, tell them its too low
  elif UserGuess < SecretNumber:
    print("Too low! Try again.")
  #ask again after telling them if its too high or too low
  UserGuess = int(input("Guess a number between 1 and 50:"))
#if the user guesses the secret number, the code doesnt go in the loop and tells them they got it right
print("Congratulaions! You guessed the number")

#######################OUTPUT################################

Guess a number between 1 and 50:123
Please enter a valid number between 1 and 50
Guess a number between 1 and 50:-12
Please enter a valid number between 1 and 50
Guess a number between 1 and 50:25
Too high! Try again.
Guess a number between 1 and 50:12
Too high! Try again.
Guess a number between 1 and 50:1
Too low! Try again.
Guess a number between 1 and 50:5
Too high! Try again.
Guess a number between 1 and 50:3
Too low! Try again.
Guess a number between 1 and 50:4
Congratulaions! You guessed the number

#######################Haunted House########################

#initilaize the 3 passwords
Password1 =  "ghost"
Password2 = "spirit"
Password3 = "phantom"

#create an attempt counter with 5 tries
counter = 5
#infinite loop
while True:
  #asks the user to input their guess
  Userinput = input("Enter the password to escape the haunted house:")
  #if their input isn't any of the 3 passwords, ask again
  if Userinput != Password1 and Userinput != Password2 and Userinput != Password3:
    print("Wrong password, you're still trapped!")
    #removes 1 attempt from counter
    counter -= 1
  #once the counter reaches 0, the user has used up all of their attempts and gives them a game over message
  if counter == 0:
    print("You're stuck in the haunted house forever!")
    break #stops the infinite loop
  #if the user guesses any of the 3 passwords successfully, the game prints a winning message.
  if Userinput == Password1 or Userinput == Password2 or Userinput == Password3:
    print("You escaped the haunted house!")
    break #stops the infinite loop

#####################OUTPUT################################

Enter the password to escape the haunted house:monkey
Wrong password, you're still trapped!
Enter the password to escape the haunted house:ghast
Wrong password, you're still trapped!
Enter the password to escape the haunted house:Baha
Wrong password, you're still trapped!
Enter the password to escape the haunted house:ghost
You escaped the haunted house!


#######################Error Fixing########################

# Course selection program
courses = ["Math", "Science", "History", "Art"]
selected_courses = []

# Ask the user to select 3 courses
# The loop allows the user to select three courses, prompting them for input during each iteration.
for i in range(3):
  #Error: The loop asks the user to choose courses more than 3 times
  #Solution: change the range to 7 from to 3 in order for it to ask 3 times
  course = input("Select a course (Math, Science, History, Art): ")
                 #Error: incomplete print statement 
                 #Solution:add a quotation
  if course in courses: # Check for valid course
    if course not in selected_courses:
      #Error: grammar mistake for "iN"
      #Solution: change "iN" to "in"
      selected_courses.append(course)
      #Error: improper variable name
      #Soluton: change "selected_course" to "selected_courses"
      print("You have selected:", course)
    else:
      print("You have already selected this course. Please try again.") # Handle duplicate selection
  else:
    print("Invalid course selected. Please try again.")
    #Error: Indentation
    #Solution: add an indentation to the print statement
# Display selected courses
print("You have selected the following courses:", selected_courses)
#Error: The variable was not called correctly
#Solution: The variable "selected_courses" should be outside the print statement after a comma

#####################OUTPUT################################

Select a course (Math, Science, History, Art): Math
You have selected: Math
Select a course (Math, Science, History, Art): History
You have selected: History
Select a course (Math, Science, History, Art): Science
You have selected: Science
You have selected the following courses: ['Math', 'History', 'Science']