#Baha Imran
#100976804


#Question 3

temp1 = int(input("Enter the first temperature (In Celcius): "))
temp2 = int(input("Enter the second temperature (In Celcius): "))
temp3 = int(input("Enter the third temperature (In Celcius): "))
temp4 = int(input("Enter the fourth temperature (In Celcius): "))
temp5 = int(input("Enter the fifth temperature (In Celcius): "))

def calc_average_temp(temp1, temp2, temp3, temp4, temp5):
    
    avg = (temp1 + temp2 + temp3 + temp4 + temp5) / 5
    return avg

def determine_rating(temp1, temp2, temp3, temp4, temp5):
    temperatures = [temp1, temp2, temp3, temp4, temp5]
    i = 0
    while i < len(temperatures):
        currenttemp = temperatures[i]
        i += 1
        if currenttemp < 0:
            print("Freezing")
        elif 0 <= currenttemp <= 10 :
            print("Cold")
        elif 11 <= currenttemp <= 20 :
            print("Mild")
        elif 21 <= currenttemp <= 30 :
            print("Warm")
        elif currenttemp > 30:
            print("Hot")
        i += 1

temperatures = [temp1, temp2, temp3, temp4, temp5]
i = 0
while i < len(temperatures):
    currenttemp = temperatures[i]
    i += 1
    print(currenttemp, " is ", determine_rating(temp1, temp2, temp3, temp4, temp5))

print("The average temperature is " + calc_average_temp(temp1, temp2, temp3, temp4, temp5))