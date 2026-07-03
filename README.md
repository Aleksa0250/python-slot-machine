# 🎰 Slot Machine Game (Python)

Simple command-line slot machine game written in Python. The project simulates a basic betting system where the player can place bets on multiple lines, spin a random slot board, and win or lose based on matching symbols.

---

## 📌 Features

- Deposit system to start the game with a balance  
- Betting on 1–3 lines  
- Random 3x3 slot board generation  
- Win detection for matching symbols in a row  
- Balance tracking system  
- Input validation and error handling  

---

## 🧠 How it works

The player starts by depositing money, then chooses the number of lines to bet on and the bet amount per line. A 3x3 board is generated with random symbols.

If all symbols in a row match, the player wins based on the value of the symbol. Winnings are added to the balance, while losses are deducted. The game continues until the player quits or runs out of money.

---

## 💻 Technologies used

- Python 3  
- random module  

---

## ▶️ How to run

Clone the repository:

git clone https://github.com/your-username/slot-machine-game.git

Navigate to the project folder:

cd slot-machine-game

Run the game:

python main.py

---

## 📊 Game rules

Symbols and values:

- A = 2x  
- B = 4x  
- C = 6x  
- D = 8x  

Win condition:
- You win if all symbols in a row match.

Payout formula:
- symbol value × bet amount  

---
