def divider():
    print("*" * 20)

def show_balance(balance):
    divider()
    print(f"Your account balance is: {balance:.2f}")
    divider()

def deposit():
    divider()
    try:
        amount = float(input("How much would you like to deposit: ").strip())
    except ValueError:
        divider()
        print("Invalid Deposit")
        divider()
        return 0
    divider()
    if  amount < 0:
        divider()
        print("Invalid Deposit")
        divider()
        return 0
    else:
        return amount

def withdrawal(balance):
    divider()
    try:
        amount = float(input("How much would you like to withdraw: ").strip())
    except ValueError:
        divider()
        print("Invalid amount")
        divider()
        return 0
    divider()
    if amount < 0:
        divider()
        print("Invalid amount")
        divider()
        return 0
    elif amount > balance:
        divider()
        print("Insufficient Funds")
        divider()
        return 0
    else:
        return amount

def main():
    balance = 0

    while True:
        print()
        divider()
        print("   Banking Program   ")
        divider()
        print("Option 1: Show Balance")
        print("Option 2: Deposit")
        print("Option 3: Withdrawal")
        print("Option 4: Exit")
        divider()

        try:
            choice = int(input("Select an option: ").strip())
        except ValueError:
            divider()
            print("Invalid input. Please enter a number.")
            divider()
            continue

        if choice == 1:
            show_balance(balance)
        elif choice == 2:
            balance += deposit()
        elif choice == 3:
            balance -= withdrawal(balance)
        elif choice == 4:
            break
        else:
            divider()
            print("Invalid selection")
            divider()

    divider()
    print("Thank You! For banking with us")
    divider()

if __name__ == '__main__':
    main()







import tkinter as tk
from tkinter import messagebox

def show_balance(balance):
    messagebox.showinfo("Balance", f"Your account balance is: {balance:.2f}")

def deposit(balance):
    try:
        amount = float(deposit_entry.get().strip())
        if amount < 0:
            messagebox.showerror("Error", "Invalid Deposit")
            return balance
        return balance + amount
    except ValueError:
        messagebox.showerror("Error", "Please enter a valid number.")
        return balance

def withdrawal(balance):
    try:
        amount = float(withdraw_entry.get().strip())
        if amount < 0:
            messagebox.showerror("Error", "Invalid amount")
            return balance
        elif amount > balance:
            messagebox.showerror("Error", "Insufficient Funds")
            return balance
        return balance - amount
    except ValueError:
        messagebox.showerror("Error", "Please enter a valid number.")
        return balance

def update_balance():
    global balance
    # Determine which button was pressed using the widget name (you can separate the functions if desired)
    if action.get() == "deposit":
        balance = deposit(balance)
    elif action.get() == "withdrawal":
        balance = withdrawal(balance)
    balance_label.config(text=f"Balance: {balance:.2f}")

def show_balance_gui():
    messagebox.showinfo("Balance", f"Your account balance is: {balance:.2f}")

# Global balance variable
balance = 0.0

# Create the main window
root = tk.Tk()
root.title("Banking App")

# Create and pack widgets
balance_label = tk.Label(root, text=f"Balance: {balance:.2f}", font=("Helvetica", 14))
balance_label.pack(pady=10)

# Entry for deposit
tk.Label(root, text="Deposit Amount:").pack()
deposit_entry = tk.Entry(root)
deposit_entry.pack()

# Entry for withdrawal
tk.Label(root, text="Withdrawal Amount:").pack()
withdraw_entry = tk.Entry(root)
withdraw_entry.pack()

# Action selection: deposit or withdrawal
action = tk.StringVar(value="deposit")
deposit_radio = tk.Radiobutton(root, text="Deposit", variable=action, value="deposit")
withdrawal_radio = tk.Radiobutton(root, text="Withdrawal", variable=action, value="withdrawal")
deposit_radio.pack()
withdrawal_radio.pack()

# Buttons for updating balance and showing balance
update_button = tk.Button(root, text="Update Balance", command=update_balance)
update_button.pack(pady=5)

show_button = tk.Button(root, text="Show Balance", command=show_balance_gui)
show_button.pack(pady=5)

exit_button = tk.Button(root, text="Exit", command=root.destroy)
exit_button.pack(pady=5)

root.mainloop()