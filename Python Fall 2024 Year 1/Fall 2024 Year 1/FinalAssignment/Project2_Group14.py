# Jumbled Words Game - Two Players
# Authors Names and Student ID's:
# Name: Samridh Khanna Student ID: 100957536
# Name: Baha Imran Student ID: 100976804
# Date: November 5, 2024

# Purpose of this code is to present a two-player game where each player is presented with a jumbled word
# and must rearrange it to form a meaningful word. The game will select random words,
# shuffle them, and check the player's answers to keep scores.

import random


def choose_rand():
#list of words we can use for the game
    word_list = ["final", "score", "play", "game", "random", "shuffle", "choice", "sample", "declare", "winner"]
#pick one random word from the list
    word = random.choice(word_list)
    return word


#mix up the letters in the chosen word
def shuffle_letters(word):
    return ''.join(random.sample(word, len(word)))

#show the final scores for both players
def final_score(Player1, Player2, Player1Final, Player2Final):
    print("The final score for " + Player1 + " is " + str(Player1Final))
    print("The final score for " + Player2 + " is " + str(Player2Final))

#declare the winner based on the scores
def declare_winner(Player1, Player2, Player1Final, Player2Final):
    if Player1Final > Player2Final:
        print(Player1+
              ", Congratulations you are the winner! Your score is " + str(Player1Final) + ". Thanks for playing!")
    elif Player2Final > Player1Final:
        print(Player2+
              ", Congratulations you are the winner! Your score is " + str(Player2Final) + ". Thanks for playing!")
    else:
        print("Both players ended with the same score. The game ends in a draw!")


def play_game():
    #main function loop to allow replayability the game and keep playing until players want to stop
    while True:
        Player1 = input("Player1 enter your name: ")
        Player2 = input("Player2 enter your name: ")

        #make sure each new word is different from the last one
        prev_answer = ""
        Answer = choose_rand()
        while Answer == prev_answer:
            Answer = choose_rand()
        prev_answer = Answer

        Useranswer = ""
        turn = 0
        Player1Final = 0
        Player2Final = 0
#switch turns between player1 and player2
        while Useranswer.lower() not in ["exit", "stop"]:
            if turn % 2 == 0:
                print(Player1 + ", your turn")
            else:
                print(Player2 + ", your turn")
#show the jumbled word to the current player
            print("Jumbled word is: " + shuffle_letters(Answer))
            Useranswer = input("Enter your answer (type exit/stop to end game): ")

            #make sure the answer has only letters
            while not Useranswer.isalpha() and Useranswer.lower() not in ["exit", "stop"]:
                print("Incorrect format! Please enter only alphabets.")
                Useranswer = input("Enter your answer or type 'exit' or 'stop' to end game: ")
            #check if the answer is correct (ignoring uppercase and lowercase)
            if Useranswer.lower() in ["exit", "stop"]:
                print("Game has ended!")
                final_score(Player1, Player2, Player1Final, Player2Final)
                declare_winner(Player1, Player2, Player1Final, Player2Final)
                break

            # Case-insensitive comparison for the answer
            if Useranswer.lower() == Answer.lower():
                print("Right Answer!")
                if turn % 2 == 0:
                    Player1Final += 1
                    print("Your score:", Player1Final, "\n")
                else:
                    Player2Final += 1
                    print("Your score:", Player2Final, "\n")

                #pick a new word, making sure it's not the same as befor
                prev_answer = Answer
                Answer = choose_rand()
                while Answer == prev_answer:
                    Answer = choose_rand()
            else:
                print("You are wrong!")
                #show the player's score for wrong answers
                if turn % 2 == 0:
                    print("Your score:", Player1Final, "\n")
                else:
                    print("Your score:", Player2Final, "\n")

            #move to the next player's turn
            turn += 1

        #ask if players want to play again
        replay = input("Do you want to play again? (Yes/No): ").strip().lower()
        while replay != "yes" and replay != "no":
            replay = input("Invalid input. Do you want to play again? (Yes/No): ").strip().lower()
        if replay == "no":
            print("Thank you for playing! Goodbye!")
            break


#starts the game
print("Welcome to the Two-Player Jumbled Words Game!")
play_game()