import random
number = random.randint(1, 100)
#Generate Random Number between 1 and 100, & assign it to the variable number


#Ask user to guess the number
guess = int(input("Guess a number between 1 and 100: "))

#Checks if the user's guess is correct
while guess != number:    
    #if its not in the range of 1 to 100, tell them its invalid
    if guess > 100 or guess < 1:
        print("Please enter a valid number between 1 and 100")
    #if the users guess is higher than the number, tell them its too high
    elif guess > number:
        print("Too high")
    #if the users guess is lower than the number, tell them its too low
    elif guess < number:
        print("Too low")
    #ask again after telling them if its too high or too low
    guess = int(input("Guess a number between 1 and 100:"))
#if the user guesses the number, the code doesnt go in the loop and tells them they got it right
print("Congratulations! You guessed the number")



