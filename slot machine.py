import tkinter as tk
from tkinter import messagebox
import random

# ——— Helper Functions ———

def divider():
    # Not used in GUI, but kept if you want console debugging
    print("*" * 20)

def spin_row():
    symbols = ['🌟', '🥀', '🍕', '🥂', '🍒', '🔔']
    return [random.choice(symbols) for _ in range(3)]

def get_payout(row, bet):
    if row[0] == row[1] == row[2]:
        symbol = row[0]
        multipliers = {
            '🥀': 2,
            '🍒': 4,
            '🍕': 6,
            '🥂': 8,
            '🔔': 10,
            '🌟': 20,
        }
        return bet * multipliers.get(symbol, 0)
    return 0

# ——— GUI Application ———

class SlotMachineApp:
    def __init__(self, root):
        self.root = root
        root.title("Python Slot Machine")

        # Global balance
        self.balance = 100

        # --- Top frame: balance display ---
        self.balance_label = tk.Label(root, text=f"Balance: ${self.balance:.2f}", font=("Helvetica", 14))
        self.balance_label.pack(pady=10)

        # --- Middle frame: the three symbol labels ---
        frame = tk.Frame(root)
        frame.pack(pady=5)

        self.symbol_labels = []
        for _ in range(3):
            lbl = tk.Label(frame, text='❔', font=("Helvetica", 32))
            lbl.pack(side=tk.LEFT, padx=5)
            self.symbol_labels.append(lbl)

        # --- Bet entry ---
        bet_frame = tk.Frame(root)
        bet_frame.pack(pady=5)
        tk.Label(bet_frame, text="Bet Amount:").pack(side=tk.LEFT)
        self.bet_entry = tk.Entry(bet_frame, width=10)
        self.bet_entry.pack(side=tk.LEFT)

        # --- Spin button ---
        self.spin_button = tk.Button(root, text="Spin", command=self.spin)
        self.spin_button.pack(pady=10)

        # --- Exit button ---
        self.exit_button = tk.Button(root, text="Exit", command=root.destroy)
        self.exit_button.pack(pady=5)

    def spin(self):
        # 1. Read and validate bet
        bet_text = self.bet_entry.get().strip()
        try:
            bet = float(bet_text)
        except ValueError:
            messagebox.showerror("Error", "Please enter a valid number.")
            return

        if bet <= 0:
            messagebox.showerror("Error", "Bet must be greater than zero.")
            return
        if bet > self.balance:
            messagebox.showerror("Error", "Insufficient funds.")
            return

        # 2. Deduct bet
        self.balance -= bet
        self.update_balance_label()

        # 3. Spin and display symbols
        row = spin_row()
        for lbl, symbol in zip(self.symbol_labels, row):
            lbl.config(text=symbol)

        # 4. Calculate payout
        payout = get_payout(row, bet)
        if payout > 0:
            messagebox.showinfo("You Won!", f"Congratulations! You won ${payout:.2f}")
        else:
            messagebox.showinfo("You Lost", "Better luck next time!")

        # 5. Add payout to balance
        self.balance += payout
        self.update_balance_label()

    def update_balance_label(self):
        self.balance_label.config(text=f"Balance: ${self.balance:.2f}")

if __name__ == '__main__':
    root = tk.Tk()
    app = SlotMachineApp(root)
    root.mainloop()





import random


def divider():
    print("*" * 20)

def spin_row():
    symbols = ['🌟', '🥀', '🍕', '🥂', '🍒', '🔔']

    return [random.choice(symbols) for _ in range(3)]

def print_row(row):
    divider()
    print("   "," | ".join(row),"   ")
    divider()

def get_payout(row, bet):
    if row[0] == row[1] == row[2]:
        if row[0] == '🥀':
            return bet * 2
        elif row[0] == '🍒':
            return bet * 4
        elif row[0] == '🍕':
            return bet * 6
        elif row[0] == '🥂':
            return bet * 8
        elif row[0] == '🔔':
            return bet * 10
        elif row[0] == '🌟':
            return bet * 20
    return 0

def main():
    balance = 100

    divider()
    print("Welcome to Pythons Slot ")
    print("Symbols: 🌟, 🥀, 🍕, 🥂, 🍒, 🔔")
    divider()

    while balance > 0:
        print(f"Current balance: ${balance:.2f}")
        bet = input("Place your bet: ").strip()
        try:
            bet = int(bet)
            if bet <= 0:
                print("Bet must be greater than zero(0)")
                continue
            elif bet > balance:
                print("Insufficient Funds")
                continue
        except ValueError:
            print("Invalid input. Please enter a bet.")
            continue

        balance -= bet
        row = spin_row()

        print("Spinning...\n")
        print(f"You bet ${bet:.2f}")
        print_row(row)

        payout = get_payout(row, bet)
        if payout > 0:
            print(f"YOU WON! 🎆🎇🎇🎉🎊✨🤩")
            print(f" Your payout is ${payout:.2f}")
        else:
            print("You Lost This Round! 😥😔")

        balance += payout

        if input("Play Another Round? (Y/N): ").strip().upper() != 'Y':
            break

    divider()
    print(f"Game Over! Your finally balance is ${balance:.2f} 🤑")
    divider()


if __name__ == '__main__':
    main()
