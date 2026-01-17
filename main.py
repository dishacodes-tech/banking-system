from bank import Bank
import utilities

def main():
    bank = Bank()

    while True:
        print("\n ****** CLI Banking System ******")
        print("1. Create Account")
        print("2. Login")
        print("3. Exit")
        print("******************************** \n ")
        choice = input("Select an option: ").strip()
        
        if choice == "1":
            while True:
                name = input("Enter username: ").strip()
                if name in bank.accounts:
                    print("Username already taken! Try a different one.")
                    continue
                if not utilities.validate_username(name):
                    continue
                break 
            password = input("Enter password: ").strip()
            bank.create_account(name, password)


        elif choice == "2":
            name = input("Enter username: ").strip()
            password = input("Enter password: ").strip()
            account = bank.login(name, password)
            if account:
                user_menu(account, bank)

        elif choice == "3":
            print("Exiting... Goodbye!")
            break

        else:
            print("Invalid option! Please choose 1, 2, or 3.")

def user_menu(account, bank):
    while True:
        print(f"\n=== Welcome, {account.name} ===")
        print("1. Deposit")
        print("2. Withdraw")
        print("3. Check Balance")
        print("4. Transaction History")
        print("5. Logout")
        choice = input("Select an option: ").strip()

        if choice == "1":
            amount = utilities.input_float("Amount to deposit: ₹")
            if account.deposit(amount):
                save_bank(bank)

        elif choice == "2":
            amount = utilities.input_float("Amount to withdraw: ₹")
            if account.withdraw(amount):
                save_bank(bank)

        elif choice == "3":
            print(f"Balance: ₹{account.get_balance()}")

        elif choice == "4":
            if not account.transactions:
                print("No transactions yet.")
            else:
                print("\n--- Transaction History ---")
                for transaction in account.transactions:
                    print(f"{transaction['date']} | {transaction['type'].capitalize()} | ₹{transaction['amount']}")
                print("---------------------------")

        elif choice == "5":
            print(f"Logged out from {account.name}")
            break

        else:
            print("Invalid option! Choose 1-5.")

def save_bank(bank):
    utilities.save_data(bank.accounts)

if __name__ == "__main__":
    main()