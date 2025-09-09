# Jumbled Words Game - Two Players
# Authors Names and Student ID's:
# Name: Samridh Khanna Student ID: 100957536
# Name: Baha Imran Student ID: idk
# Date: November 5, 2024

# Purpose of this code is to present a two-player game where each player is presented with a jumbled word
# and must rearrange it to form a meaningful word. The game will select random words,
# huffle them, and check the player's answers to keep scores.

import random

def choose_rand():
    # words to be used in the list
    word_list = ["final", "score", "play", "game", "random", "shuffle", "choice", "sample", "declare", "winner"]
    # Select a random word from the list
    word = random.choice(word_list)
    return word

# this function is to shuffle the chosen word
def shuffle_letters(word):
    return ''.join(random.sample(word, len(word)))







def final_score(Player1, Player2, Player1Final, Player2Final):
    print("The final score for " + Player1 + " is " + str(Player1Final))
    print("The final score for " + Player2 + " is " + str(Player2Final))

def declare_winner(Player1, Player2, Player1Final, Player2Final):
    if Player1Final > Player2Final:
        print(Player1, "Congratulations you are the winner! Your score is " + str(Player1Final) + " Thanks for playing!")
    elif Player2Final > Player1Final:
        print(Player2, "congratulations you are the winner! Your score is " + str(Player2Final) + ". Thanks for playing!")
    elif (Player1Final == Player2Final):
        print("Both players ended with the same score. The game ends in a draw!")

def play_game():
    Player1 = input("Player1 enter your name:")
    Player2 = input("Player2 enter your name:")
    Answer = choose_rand()  # Ensure a random word is chosen
    Useranswer = ""
    turn = 0
    Player1Final = 0
    Player2Final = 0

    while Useranswer.lower() != "exit":
        if turn % 2 == 0:
            print(Player1 + " your turn")
        else:
            print(Player2 + " your turn")
        print("Jumbled word is: " + shuffle_letters(Answer))
        Useranswer = input("Enter your answer or type 'exit' to end game: ")
        
        if Useranswer.lower() == "exit":
            print("Game has ended!")
            final_score(Player1, Player2, Player1Final, Player2Final)
            declare_winner(Player1, Player2, Player1Final, Player2Final)
            break
        if not Useranswer.isalpha():
            print("Incorrect format! Please enter the correct format (only alphabets)")
            Useranswer = input("Enter your answer or type 'exit' to end game: ")
        if Useranswer == Answer:
            print("Right Answer!")
            if turn % 2 == 0:
                Player1Final += 1
                print("Your score:", Player1Final, "\n")
            else:
                print("Your score:", Player2Final, "\n")
                Player2Final += 1
            Answer = choose_rand()  # Get a new word for the next round
        elif Useranswer != Answer:
            print("Wrong Answer!")
            if turn % 2 == 0:
                print("Your score:", Player2Final, "\n")
            else:
                print("Your score:", Player1Final, "\n")
        
        turn += 1



print("Welcome to Two-Player-Jumbled-Words Game")
play_game()
