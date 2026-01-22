##Variables
welcome_message = "********Welcome to the Clever Banking System*******"

menu = "1. Withdraw Money \n2. Deposit Money \n3. Pin Reset \n4. Transactions"

client = {
    "name": "Mark Godwin",
    "pin": "8902",
    "phone_number": "0762347716",
    "balance": 2000000
}
transactions_list = []

### Functions
def pin_reset():
    phone_number = input("Enter the phone Number attached to this account.")
    
    if phone_number == client["phone_number"]:
        new_pin = input("Enter your new pin")
        client["pin"] = new_pin

def withdraw(amount):
    pin_entry = input()
    if pin_entry == client["pin"]:
        if amount < client["balance"]:
            client["balance"] -= amount
            transactions_list.append(f"Withdrew UGX {amount}")
        else:
            print("Insufficient Balance. Please Deposit More money on your account First.")
    else:
        print("Wrong Pin")
        prompt = input("Do you want a pin reset (Yes or no)")
        
def deposit(amount):
    client["balance"]+= amount
    transactions_list.append(f"Deposited UGX {amount}")
    print(f"The transction was Successful 🎉. New balance: UGX {client['balance']}")

def transactions():
    n = 1
    for transaction in transactions_list:
        print(f"{n} {transaction}")

import time

while True:
    print(welcome_message)
    print("Loading...")
    time.sleep(10)
    print(menu)
    option = int(input("Please Enter your Option: "))
    if option == 1:
        amount = int(input(f"Enter Amount to Withdraw (Account Balance: UGX {client['balance']})"))
        withdraw(amount)
    elif option == 2:
        amount = int(input("Enter amount to Deposit: "))
        deposit(amount)
    elif option == 3:
        pin_reset()
    elif option == 4:
        transactions()