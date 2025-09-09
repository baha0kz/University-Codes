import random
#initialize dice variable
dice = 0
PlayerA = input("Player A, enter your name: ")
PlayerB = input("Player B, enter your name: ")
#Prompt user to input Player A and Player B names

#Once user inputs names, start the game
while dice != 6:
    input(PlayerA + " press enter to roll.")
    dice = random.randint(1, 6)
    print(PlayerA, "rolled a", dice)
    #The dice rolls for player A and prints the result
    if dice == 6:
        print(PlayerA, "wins")
        break
    #If player A rolls a 6, player A wins and ends the loop/game


    dice = random.randint(1, 6)
    input(PlayerB + " press enter to roll.")
    print(PlayerB, "rolled a", dice)
    #The dice rolls for player B and prints the result
    if dice == 6:
        print(PlayerB, "wins")
        break
    #If player B rolls a 6, player B wins and ends the loop/game