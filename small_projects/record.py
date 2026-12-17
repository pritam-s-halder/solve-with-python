# supermarket inventory
import json
import os
from datetime import datetime

DATA_FILE = "inventory.json"
DATE_FORMAT = "%d-%m-%Y"

def load_inventory():
    if os.path.exists(DATA_FILE):
        with open(DATA_FILE, "r", encoding="utf-8") as f:
            return json.load(f)
    return {}

def save_inventory(inv):
    with open(DATA_FILE, "w", encoding="utf-8") as f:
        json.dump(inv, f, indent=2, ensure_ascii=False)


def norm(name):
    return name.strip().lower()

def valid_date(text):
    try:
        datetime.strptime(text.strip(), DATE_FORMAT)
        return True
    except ValueError:
        return False

def add_record(inv, name, category, expiry, price, quantity):
    key = norm(name)
    if key in inv:
        print(f"{name} already exists. Use update instead.")
        return
    inv[key] = {
        "name": name.strip(),
        "category": category.strip(),
        "expiry": expiry.strip(),
        "price": float(price),
        "quantity": int(quantity)
    }
    save_inventory(inv)
    print(f"{name}, {category}, {expiry}, Rs.{price}, qty {quantity} added.")

def search_record(inv, name):
    item = inv.get(norm(name))
    if item:
        print(f"{item['name']} | {item['category']} | expires {item['expiry']} | Rs.{item['price']} | qty {item['quantity']}")
    else:
        print(f"{name} is unavailable.")

def update_record(inv, name, expiry, price=None, quantity=None):
    key = norm(name)
    if key not in inv:
        print("Item is unavailable.")
        return
    if expiry:
        inv[key]["expiry"] = expiry.strip()
    if price is not None:
        inv[key]["price"] = float(price)
    if quantity is not None:
        inv[key]["quantity"] = int(quantity)
    save_inventory(inv)
    print(f"{name} updated.")

def delete_record(inv, name):
    key = norm(name)
    if key in inv:
        del inv[key]
        save_inventory(inv)
        print(f"{name} deleted.")
    else:
        print("Item not found.")

def view_records(inv):
    if not inv:
        print("No records.")
        return
    for key, item in inv.items():
        print(f"{item['name']} : {item['category']} : {item['expiry']} : Rs.{item['price']} : qty {item['quantity']}")

def get_float(prompt):
    while True:
        try:
            return int(input(prompt))
        except ValueError:
            print("Enter a valid whole number.")

def get_date(prompt):
    while True:
        text = input(prompt)
        if valid_date(text):
            return text
        print(f"Enter date as DD-MM-YYYY.")

def main():
    inventory = load_inventory()
    while True:
        print("\ninventory record system")
        print("1. Add record\n2. Search record\n3. Update record")
        print("4. Delete record\n5. View records\n6. Exit")
        choice = input("Enter your choice (1-6): ").strip()

        if choice == "1":
            name = input("Enter item name: ")
            category = input("Enter item category: ")
            expiry = input("Enter expiry date: ")
            price = input("Enter item price: ")
            quantity = input("Enter item quantity: ")
            add_record(inventory, name, category, expiry, price, quantity)
        elif choice == "2":
            search_record(inventory, input("Enter item name: "))
        elif choice == "3":
            name = input("Enter item name: ")
            expiry = input("Enter expiry date: ")
            price = input("Enter item price: ")
            quantity = input("Enter item quantity: ")
            update_record(inventory, name, expiry, price, quantity)
        elif choice == "4":
            delete_record(inventory, input("Enter item name: "))
        elif choice == "5":
            view_records(inventory)
        elif choice == "6":
            print("Closing the program...")
            break
        else:
            print("Invalid choice. Enter from 1 to 6")

if __name__ == "__main__":
    main()