import os , json 
from account import Account

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
DATA_FILE = os.path.join(BASE_DIR, "data.json")  


def load_data():
    try:
        with open(DATA_FILE, "r") as f:
            content = f.read().strip()
            if not content: 
                return {}
            data = json.loads(content)
        accounts = {}
        for name, info in data.items():
            accounts[name] = Account(
                name=name,
                password=info["password"],
                balance=info.get("balance", 0),
                transactions=info.get("transactions", [])
            )
        return accounts
    except FileNotFoundError:
        return {}  
    except json.JSONDecodeError:
        return {}        

def save_data(accounts):
    data = {}
    for name, acc in accounts.items():
        data[name] = {
            "password": acc.password,
            "balance": acc.balance,
            "transactions": acc.transactions
        }
    with open(DATA_FILE, "w") as f:
        json.dump(data, f, indent=4)

def validate_username(name):
    if not name.isalnum():
        print("Username can only contain letters and numbers!")
        return False
    if name[0].isdigit():
        print("Username cannot start with a number!")
        return False
    return True

def input_float(prompt):
    while True:
        try:
            value = float(input(prompt))
            return value
        except ValueError:
            print("Invalid number! Please enter a numeric value.")