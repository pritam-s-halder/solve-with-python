# supermarket inventory
inventory = {}

def norm(name):
    return name.strip().lower()

def add_record(name, category, expiry):
    key = norm(name)
    if key in inventory:
        print(f"{name} already exists. Use update instead.")
        return
    inventory[key] = {"category": category.strip(), "expiry": expiry.strip()}
    print(f"{name}, {category}, {expiry} of item is added.")

def search_record(name):
    item = inventory.get(norm(name))
    if item:
        print(f"{name} | {item['category']} | expires {item['expiry']} - available.")
    else:
        print(f"{name} is unavailable.")

def update_record(name, expiry):
    key = norm(name)
    if key in inventory:
        inventory[key]["expiry"] = expiry.strip()
        print(f"{name}, {expiry} of item is updated.")
    else:
        print("Item is unavailable.")

def delete_record(name):
    key = norm(name)
    if key in inventory:
        del inventory[key]
        print(f"{name} is deleted.")
    else:
        print("Item not found.")

def view_records():
    if not inventory:
        print("No records.")
        return
    for name, item in inventory.items():
        print(f"{name} : {item['category']} : {item['expiry']}")

def main():
    while True:
        print("\ninventory record system")
        print("1. Add record\n2. Search record\n3. Update record")
        print("4. Delete record\n5. View records\n6. Exit")
        choice = input("Enter your choice (1-6): ").strip()

        if choice == "1":
            add_record(input("Enter item name: "),
                       input("Enter item category: "),
                       input("Enter expiry date of item: "))
        elif choice == "2":
            search_record(input("Enter item name: "))
        elif choice == "3":
            update_record(input("Enter item name: "),
                          input("Enter expiry date of item: "))
        elif choice == "4":
            delete_record(input("Enter item name: "))
        elif choice == "5":
            view_records()
        elif choice == "6":
            print("Closing the program....")
            break
        else:
            print("Invalid choice. Enter from (1-6)")

if __name__ == "__main__":
    main()