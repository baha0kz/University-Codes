#Baha Imran
#100976804

#Question 9 (10 marks)

#Write a function to calculate the net balance of a bank account based on a series of transactions
transactions = []
transactionamount = int(input("Enter the number of transactions: "))
for i in range(transactionamount):
    transaction = input("Transaction " + str(i + 1) + ": ")
    transactions.append(transaction)

def calculate_balance(transactions):
    balance = 0
    for i in range(len(transactions)):
        if transactions[i].startswith("W"):
            transactions[i].split(" ")
            balance -= int(transactions[i][2:])
        elif transactions[i].startswith("D"):
            balance += int(transactions[i][2:])
    return balance

balance = calculate_balance(transactions)
print("Final Balance: " $+ str(balance))