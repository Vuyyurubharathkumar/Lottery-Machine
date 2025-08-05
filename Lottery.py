import random #this module is used to generate random numbers or symbols

#declaring the variables in capital letters will help to identify them as constants and not change them later in the code
MAX_LINES = 3 # Maximum number of lines a player can bet on
MAX_BET = 100  # Maximum amount a player can bet on each line
MIN_BET = 1 # Minimum amount a player can bet on each line

ROWS = 4 # Number of rows in the slot machine
COLS = 4 # Number of columns in the slot machine

slot_symbols = {"A":30, "B":20, "C":10, "D":5, "E":2, "F":1} # Dictionary of symbols and their repetition counts.
symbol_values= {"A":9, "B":8, "C":7, "D":6, "E":5, "F":4}

def check_winnings(columns, lines, bet, values):
    winnings = 0
    winning_lines = [] #list to keep track of the winning lines
    for line in range(lines):
        symbol = columns[0][line] #getting the symbol of the first column in the current line
        for column in columns:
            symbol_to_check = column[line]
            if symbol != symbol_to_check:
                break
            else:
                winnings += values[symbol] * bet
                winning_lines.append(line + 1) #adding 1 to the line number to make it more user friendly
    return winnings, winning_lines


def get_slot_machine_spin(rows,cols, symbols):
    all_symbols = []
    for symbol, slot_symbols in symbols.items(): #iterating through the dictionary using "items" it will  
        # be easier to iterate through the symbols and their counts, that means the key and value of the dictionary are returned 
        #at the same time.
        for _ in range(slot_symbols): #this loop will run for the number of times the symbols is repeated and then
            all_symbols.append(symbol)# appending the symbol to the all_symbols list.
    columns =[]
    for col in range(cols):
        column = [] #creating an empty list for each column
        #since we are removing the symbols from the all_symbols list, we need to make a copy of it
        current_symbols = all_symbols[:] #this will create a copy of the all_symbols list. If we don't use [:],
        #whatever changes we make to the all_symbols list will also change the current_symbols list. so to avoid that we use [:]
        for row in range(rows): 
            value = random.choice(current_symbols)
            current_symbols.remove(value)#here we are removing the value from the current_symbols list so that it won't be repeated in the same column
            column.append(value) #appending the value to the column list
        columns.append(column) #appending the column list to the columns list
    return columns #returning the columns list

#we can also take the variable of one function and use it in another function. Like here we are using the columns 
#variable in the print_slot_machine function
def print_slot_machine(columns):
    for row in range(len(columns[0])): #this iteration will assume that there is at least one row in the columns list
        for i, column in enumerate(columns): #enumerate will return the index and the value of the column
            if i != len(columns) - 1: #this condition will check if the current column is not the last column
                print(column[row], end=" | ") #if it is not the last column, it will print the value of the column and a pipe symbol
            else:   
                print(column[row]) #if it is the last column, it will print the value of the column without a pipe symbol
            
        
def deposit():
    while True:
        amount =input("Enter the amount to deposit: $")
        if amount.isdigit(): #this line checks if the input is a number
            amount = int(amount)
            if amount> 0:
                break # if the number is greater than 0, it breaks the loop
            else:
                print("Amount must be greater than 0. Please try again.")
        else:
            print("Please enter a number.")
    return amount
            
def get_number_of_lines():   
    while True:
        lines =input(f"Enter the number of lines to bet on 1 - {MAX_LINES}?")
        if lines.isdigit(): #this line checks if the input is a number
            lines = int(lines)
            if 1 <= lines <=MAX_LINES: #checks if the number is between 1 and MAX_LINES
                break # if the number is greater than 0, it breaks the loop
            else:
                print("Enter a valid number of lines.")
        else:
            print("Please enter a number.")
    return lines

def get_bet():
    while True:
        amount = input("What would you like to bet on each line? $")
        if amount.isdigit(): #this line checks if the input is a number
           amount = int(amount)
           if MIN_BET <= amount <= MAX_BET: #checks if the number is between MIN_BET and MAX_BET
                break # if the number is in between Min and Max Bet, it breaks the loop
           else:
                print(f"Amount must be between ${MIN_BET} and ${MAX_BET}. Please try again.")
        else:
            print("Please enter a number.")
    return amount

def spin(balance):
    lines = get_number_of_lines()
    while True:
        bet = get_bet()
        total_bet = bet * lines
        if total_bet > balance: # checks whether the total bet is exceeding the balance deposited.
            print(f"You do not have enough to bet that amount, your current balance is ${balance} but your total bet is ${total_bet}. Please try again.")
        else:
            break
    print(balance, lines, bet)
    print(f"You are betting ${bet} on {lines} lines. Total bet is equal to ${total_bet}")
    slots = get_slot_machine_spin(ROWS, COLS, slot_symbols) #we are using ROWS and COLS to get the number of rows and columns in the slot machine
    print_slot_machine(slots)
    winnings, winning_lines = check_winnings(slots, lines, bet, symbol_values)
    print(f"You won ${winnings}.")
    print(f"You won on lines:", *winning_lines) #the * operator is used to unpack the list and print the values without brackets and commas
    return winnings - total_bet #returning the winnings minus the total bet to update the balance


def main():
    balance = deposit()
    while True:
        print(f"Current balance is ${balance}.")
        answer = input("Press enter to play (q to quit).")
        if answer == "q":
            break
        balance += spin(balance) #updating the balance with the winnings or losses from the spin function
    print(f"You left with ${balance}. Thanks for playing!")
    
main()
    