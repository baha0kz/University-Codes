#Baha Imran
#100976804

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