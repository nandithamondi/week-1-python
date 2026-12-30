def check_balance(balance):
    print("Your current balance is: ", balance)
    return balance

def deposit(balance):
    amount=float(input("Enter amount to deposit: "))

    if amount>0:
        balance = balance + amount
        print("Amount deposited successfully")
    else:
        print("Invalid amount")

    return balance

def withdraw(balance):
    amount=float(input("Enter amount to withdraw: "))

    if amount<=0:
        print("Invalid input")
    elif amount <= balance:
        balance = balance - amount
        print("Please collect your money")
    else:
        print("Insufficient money")

    return balance

pin = 1234
balance = 10000

user_pin = int(input("Enter your pin: "))
if user_pin == pin:
    print("\nLogin successful")

    while True:
        print("\n-----ATM menu-----")
        print("1.Check balance")
        print("2.Deposit")
        print("3.Withdraw")
        print("4.Exit")

        choice=int(input("Enter your choice: "))

        if choice == 1:
            check_balance(balance)
        elif choice == 2:
            balance = deposit(balance)
        elif choice == 3:
            balance = withdraw(balance)
        elif choice == 4:
            print("Thank you for using ATM")
            break
        else:
            print("Invalid choice")

else:
    print("Incorrect PIN, login failed.")
