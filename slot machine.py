import random

MAX_LINES = 3
MIN_BET = 1
MAX_BET = 100

ROWS = 3
COLS = 3

SYMBOL_VALUES = {
    "A": 2,
    "B": 4,
    "C": 6,
    "D": 8
}

def deposit():

    while True:
        try:
            deposit=int(input("Enter deposit:"))
            if deposit <=0:
                print("Deposit must be bigger than 0")
            else:
                break
        except ValueError:
            print("You did not enter a number!")

    return deposit


def get_bet():
    while True:
        try:
            bet=int(input("Enter a bet from 1 to 100:"))
            if bet < MIN_BET or bet > MAX_BET:
                print("You have not entered the valid bet!")
            else:
                break
        except ValueError:
            print("You did not enter a number!")
    return bet

def get_lines():
    while True:
        try:
            lines = int(input(f"Enter the number of lines from 1 to 3: "))
            if lines <1  or lines > MAX_LINES:
                print("You have not entered a number from 1 to 3!")
            else:
                break
        except ValueError:
            print("Enter a valid number")
    return lines

def pravljenje_table():
    symbols = list(SYMBOL_VALUES)

    board = []

    for x in range(ROWS):
        row = []
        for x in range(COLS):
            row.append(random.choice(symbols))
        board.append(row)

    return board


def print_board(board):
    for row in board:
        print(" | ".join(row))


def check_wins(board, lines, bet):
    winnings = 0
    winning_lines = []

    for line in range(lines):

        if board[line][0] == board[line][1] == board[line][2]:

            symbol = board[line][0]

            winnings += SYMBOL_VALUES[symbol] * bet

            winning_lines.append(line + 1)

    return winnings, winning_lines


def spin(balance, lines, bet):
    total_bet = lines * bet

    if total_bet > balance:
        print("Not enough money")
        return 0

    print(f"\nBetting {bet} on {lines} lines")
    print(f"Total bet: {total_bet}\n")

    board =pravljenje_table()

    print_board(board)

    winnings, winning_lines = check_wins(board, lines, bet)

    print(f"\nYou won: {winnings}")

    if winning_lines:
        print("Winning lines:", *winning_lines)
    else:
        print("No winning lines")

    return winnings - total_bet


def main():
    balance = deposit()

    lines = get_lines()
    bet = get_bet()

    while True:

        print(f"\nCurrent balance: {balance}")

        choice = input("Press Enter to spin | c = change bet | q = quit: ").lower()

        if choice == "q":
            break

        if choice == "c":
            lines = get_lines()
            bet = get_bet()
            continue

        balance += spin(balance, lines, bet)

        if balance <= 0:
            print("You are out of money!")
            break

    print(f"\nYou left with {balance}")


if __name__ == "__main__":
    main()