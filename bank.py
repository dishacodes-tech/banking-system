from account import Account
import utilities

class Bank:
    def __init__(self):
        self.accounts = utilities.load_data()

    def create_account(self, name, password):
        name = name.strip()  
        if name in self.accounts:
            print("Username already taken!")
            return None
        if not utilities.validate_username(name):
            return None

        account = Account(name, password)
        self.accounts[name] = account

        utilities.save_data(self.accounts)
        print(f"Account created successfully for '{name}'")
        return account
    
    def login(self, name, password):
        name = name.strip()
        account = self.accounts.get(name)
        if not account:
            print("No such account!")
            return None
        if account.password != password:
            print("Incorrect password!")
            return None
        print(f"Logged in as '{name}'")
        return account