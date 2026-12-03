# Banking System

name = input("Enter your name: ")

balance = 0
transactions = []

def show_menu():
    print("\n===== Banking System =====")
    print("1. Show Balance")
    print("2. Deposit Money")
    print("3. Withdraw Money")
    print("4. Account Information")
    print("5. Transaction History")
    print("6. Exit")

def show_balance():
    print("Your balance is:", balance)

def deposit():
    global balance

    amount = float(input("Enter deposit amount: "))

    if amount > 0:
        balance += amount
        transactions.append("Deposit: " + str(amount))
        print("Deposit successful!")
        print("New balance:", balance)
    else:
        print("Invalid amount!")

def withdraw():
    global balance

    amount = float(input("Enter withdrawal amount: "))

    if amount <= 0:
        print("Invalid amount!")

    elif amount > balance:
        print("Insufficient balance!")

    else:
        balance -= amount
        transactions.append("Withdraw: " + str(amount))
        print("Withdrawal successful!")
        print("New balance:", balance)

def account_info():
    print("\n===== Account Information =====")
    print("Account holder:", name)
    print("Current balance:", balance)

def transaction_history():
    print("\n===== Transaction History =====")

    if len(transactions) == 0:
        print("No transactions yet.")

    else:
        for transaction in transactions:
            print(transaction)

while True:
    show_menu()

    choice = input("Choose an option (1-6): ")

    if choice == "1":
        show_balance()

    elif choice == "2":
        deposit()

    elif choice == "3":
        withdraw()

    elif choice == "4":
        account_info()

    elif choice == "5":
        transaction_history()

    elif choice == "6":
        print("Thank you for using our banking system!")
        break

    else:
        print("Invalid choice! Please try again.")
