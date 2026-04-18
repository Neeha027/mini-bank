# -------------------------------
# BANK PROJECT USING DECORATOR
# -------------------------------

accounts = {}   # store user data

# 🔹 Decorator for checking account
def account_required(func):
    def wrapper():
        acc_no = input("Enter Account Number: ")
        if acc_no in accounts:
            return func(acc_no)
        else:
            print("❌ Account not found")
    return wrapper


# 🔹 Create Account
def create_account():
    acc_no = input("Create Account Number: ")
    name = input("Enter Name: ")
    balance = int(input("Enter Initial Balance: "))

    accounts[acc_no] = {"name": name, "balance": balance}
    print("✅ Account Created Successfully")


# 🔹 Check Balance
@account_required
def check_balance(acc_no):
    print("💰 Balance:", accounts[acc_no]["balance"])


# 🔹 Deposit
@account_required
def deposit(acc_no):
    amount = int(input("Enter amount to deposit: "))
    accounts[acc_no]["balance"] += amount
    print("✅ Deposited Successfully")
    print("💰 New Balance:", accounts[acc_no]["balance"])


# 🔹 Withdraw
@account_required
def withdraw(acc_no):
    amount = int(input("Enter amount to withdraw: "))
    if accounts[acc_no]["balance"] >= amount:
        accounts[acc_no]["balance"] -= amount
        print("✅ Withdraw Successful")
        print("💰 Remaining Balance:", accounts[acc_no]["balance"])
    else:
        print("❌ Insufficient Balance")


# 🔹 Menu System
while True:
    print("\n🏦 WELCOME TO PYTHON BANK")
    print("1. Create Account")
    print("2. Check Balance")
    print("3. Deposit")
    print("4. Withdraw")
    print("5. Exit")

    choice = input("Enter your choice: ")

    if choice == "1":
        create_account()

    elif choice == "2":
        check_balance()

    elif choice == "3":
        deposit()

    elif choice == "4":
        withdraw()

    elif choice == "5":
        print("Thank you for using bank 😊")
        break

    else:
        print("❌ Invalid choice")