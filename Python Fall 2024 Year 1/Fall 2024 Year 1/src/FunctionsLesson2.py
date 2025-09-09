# # def triangleArea(base, height) :
# #   area = base * height / 2
# #   print(area)



# import random
# # #initialize coin variable
# # counter = 10

# # dice = random.randint(1, 2)
# # if dice == 1:
# #     print("got heads")
# #     dice = random.randint(1, 2)
# # else:
# #     print("got tails")
# #     dice = random.randint(1, 2)

# # while True: 
# #     Rolldice = input("Would you like to roll the dice? (y/n):")
# #     if Rolldice == "y":
# #         dice = random.randint(1, 6)
# #         print("You rolled a", dice)
# #     else:
# #         break

# import random
# number = random.randint(1, 100)
# #Generate Random Number between 1 and 100, & assign it to the variable number

# counter = 0

# #Ask user to guess the number
# guess = int(input("Guess a number between 1 and 100: "))

# #Checks if the user's guess is correct
# while guess != number:    
#     #if its not in the range of 1 to 50, tell them its invalid
#     if guess > 100 or guess < 1:
#         print("Please enter a valid number between 1 and 100")
#     #if the users guess is higher than the number, tell them its too high
#     elif guess > number:
#         print("Too high")
#         counter += 1
#     #if the users guess is lower than the number, tell them its too low
#     elif guess < number:
#         print("Too low")
#         counter += 1
#     #ask again after telling them if its too high or too low
#     UserGuess = int(input("Guess a number between 1 and 50:"))
# #if the user guesses the number, the code doesnt go in the loop and tells them they got it right
# print("Congratulaions! You guessed the number in", counter, "attempts!")

def main():

    print("The answer is", magic(5))

def magic(num):

    answer = num + 2 * 10

    return answer

main()

