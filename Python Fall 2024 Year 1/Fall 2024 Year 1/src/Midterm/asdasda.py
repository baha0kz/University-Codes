#Baha Imran
#100976804


# Statement of Commitment to Academic Integrity

# As a member of the Ontario Tech University community, I share our community’s
# commitment to the highest standards of academic integrity and excellence in all
# dimensions of our work.

# I, therefore, promise that I will not lie, cheat, or use any unauthorized aids or assistance to
# complete any of my essays, assignments, and exams. I further promise that I will not offer
# any unauthorized assistance to any of my fellow students, and I promise that I will not ask
# any of my fellow students for unauthorized assistance. I promise that the work I submit is
# my own and that where I have drawn on the work of others, I have included proper
# attribution for my sources.

# Baha Imran and 100976804

#Question 3
temp = 0
totaltemp = []
def calc_average_temp(totaltemp):
    
    avg = (totaltemp[1] + totaltemp[2] + totaltemp[3] + totaltemp[4] + totaltemp[5]) / 5
    return avg
def determine_rating(temp):
        if temp < 0:
            print("Freezing")
        elif 0 <= temp <= 10 :
            print("Cold")
        elif 11 <= temp <= 20 :
            print("Mild")
        elif 21 <= temp <= 30 :
            print("Warm")
        elif temp > 30:
            print("Hot")
        i += 1

#ask user to input temperature 5 times
for i in range(0, 5):
    temp = int(input("Enter the temperature (In Celcius): "))
    print(temp, " is ", determine_rating(temp))
    totaltemp.append(temp)
    i += 1 


print("The average temperature is " + calc_average_temp(totaltemp))