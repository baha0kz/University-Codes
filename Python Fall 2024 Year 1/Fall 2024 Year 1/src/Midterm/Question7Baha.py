#Baha Imran
#100976804
#Question 7

import random
def RunDiceGame():
    dice = random.randint(1, 6)


    guess = int(input("Guess the number on the dice: "))
    guesscount = 0

    #Checks if the user's guess is correct
    while guess != dice:    
        #if its not in the range of 1 to 100, tell them its invalid
        if guess > 6 or guess < 1:
            print("Please enter a valid number between 1 and 6")
        #if the users guess is higher than the number, tell them its too high
        elif guess > dice:
            print("Too high")
            guesscount += 1
        #if the users guess is lower than the number, tell them its too low
        elif guess < dice:
            print("Too low")
            guesscount += 1
        #ask again after telling them if its too high or too low
        guess = int(input("Guess a number between 1 and 6:"))
    #if the user guesses the number, the code doesnt go in the loop and tells them they got it right
    print("Congratulations! You guessed the number in", guesscount, "attempts!")
Playagain = True
while Playagain == True:
    RunDiceGame()
    Again = input("Would you like to play again? (y/n)")

    if Again == "y":
      Playagain = True
    else:
        print("Thank you for playing!")
        Playagain = False




    
    
   