import json
from decimal import Decimal, InvalidOperation
print("Wallet App")
assets = {}
balance = Decimal("0")

DATA_FILE = "data.json"

def save_data(balance, assets):
    assets_to_save = {}
    for name, info in assets.items():
        assets_to_save[name] = {
            "amount" : str(info["amount"]),
            "buy price" : str(info["buy price"])
        }
    data = {"balance" : str(balance), "assets" : assets_to_save}

    with open(DATA_FILE, "w", encoding="utf-8") as dosya:
        json.dump(data, dosya, ensure_ascii=False, indent=2)
    
def read_positive_decimal(prompt):
    text = input(prompt)
    try:
        value = Decimal(text)
        if not value.is_finite():
            return None
    except InvalidOperation:
        return None
    if value <= 0:
        return None
    return value

def show_balance(balance):
    print()
    print("--Show Balance--")
    print(f"Your balance is: {balance:.2f}$")
    
def add_money(balance):
    print()
    print("--Add Money--")
    add_money_amount = read_positive_decimal("Enter amount to add: ")
    if add_money_amount is None:
        print("Please enter a positive number.")
        return balance
    balance += add_money_amount
    print(f"Your new balance is {balance:.2f}$")
    return balance

def withdraw_money(balance):
    print()
    print("--Withdraw Money--")
    withdraw_money_amount = read_positive_decimal("Enter amount to withdraw: ")
    if withdraw_money_amount is None:
        print("Please enter a positive number.")
        return balance
    if withdraw_money_amount > balance:
        print("Insufficient balance.")
        return balance
    balance -= withdraw_money_amount
    print(f"Your new balance is {balance:.2f}$")
    return balance
    
def show_menu():
    print()
    print("1-)Show Balance")
    print()
    print("2-)Add Money")
    print()
    print("3-)Withdraw Money")
    print()
    print("4-)Add Assets")
    print()
    print("5-)List Assets")
    print()
    print("6-)Sell Asset")
    print()
    print("7-)Exit")
    print()

def add_assets(assets):
    print("--Add Assets--")
    assets_name = input("Enter assets name: ").strip().upper()
    if not assets_name:
        print("Asset name cannot be empty.")
        return assets
    assets_amount = read_positive_decimal("Enter the assets amount: ")
    if assets_amount is None:
        print("Please enter a positive number.")
        return assets
    
    assets_buy_price = read_positive_decimal("Enter the buy price: ")
    if assets_buy_price is None:
        print("Please enter a positive number.")
        return assets
    
    if assets_name in assets:
        assets[assets_name]["buy price"] = ((assets[assets_name]["buy price"] * assets[assets_name]["amount"]) + (assets_buy_price * assets_amount)) / (assets[assets_name]["amount"] + assets_amount)
        assets[assets_name]["amount"] += assets_amount
    else:
        assets[assets_name] = {"amount" : assets_amount, "buy price": assets_buy_price}
    return assets

def list_assets(assets):
    if not assets:
        print("No assets yet.")
        return
    else:
        print("--Your Assets--")
        for name, info in assets.items():
            print(f"{name}: {info["amount"]} units, average buy price: {info["buy price"]:.2f}$")

def sell_asset(assets):
    asset_name = input("Which asset would you like to sell? ").strip().upper()
    if asset_name in assets:
        asset_selling_amount = read_positive_decimal("How many would you like to sell? ")
    else:
        print("You do not have this asset.")
        return
    if asset_selling_amount is None:
        print("Please enter a positive amount.")
        return
    if asset_selling_amount > assets[asset_name]["amount"]:
        print("You do not have enough units.")
        return
    assets[asset_name]["amount"] -= asset_selling_amount
    print(f"You sold {asset_selling_amount} {asset_name}")
    if assets[asset_name]["amount"] == 0:
        del assets[asset_name]

while True:
    show_menu()
    choice = input("Your Choice: ").strip()
    if choice == "1":
       show_balance(balance)
    elif choice == "2":
       balance = add_money(balance)
    elif choice == "3":
        balance = withdraw_money(balance)
    elif choice == "4":
        assets = add_assets(assets)
    elif choice == "5":
        list_assets(assets)
    elif choice == "6":
        sell_asset(assets)
    elif choice == "7":
        print()
        print("--Exit--")
        break
    else:
        print("Invalid choice. Please try again.")

save_data(balance, assets)