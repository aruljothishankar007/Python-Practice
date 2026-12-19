
# SMART LOST AND FOUND SYSTEM

lost_items = []
found_items = []


# MAIN MENU

def main():

    print("\n===== SMART LOST AND FOUND SYSTEM =====")
    print("1. Add Lost Item")
    print("2. Add Found Item")
    print("3. View Lost Items")
    print("4. View Found Items")
    print("5. Search Item")
    print("6. Search Location")
    print("7. Delete Lost Item")
    print("8. Delete Found Item")
    print("9. Exit")


# USER INPUT

def user_input():

    while True:

        main()

        choice = input("\nEnter your choice: ")

        if choice == "1":
            add_lost_item()

        elif choice == "2":
            add_found_item()

        elif choice == "3":
            view_lost_items()

        elif choice == "4":
            view_found_items()

        elif choice == "5":
            search_item()

        elif choice == "6":
            search_location()

        elif choice == "7":
            delete_lost_item()

        elif choice == "8":
            delete_found_item()

        elif choice == "9":
            print("Thank you for using the system!")
            break

        else:
            print("Invalid choice! Try again.")


# ADD FOUND ITEM

def add_found_item():

    print("\n--- ADD FOUND ITEM ---")

    name = input("Enter item name: ")
    location = input("Enter location: ")
    date = input("Enter date: ")
    contact = input("Enter contact number: ")

    item = {
        "name": name,
        "location": location,
        "date": date,
        "contact": contact,
        "status": "Found"
    }

    found_items.append(item)

    print("Found item added successfully!")


# ADD LOST ITEM

def add_lost_item():

    print("\n--- ADD LOST ITEM ---")

    name = input("Enter item name: ")
    location = input("Enter location: ")
    date = input("Enter date: ")
    contact = input("Enter contact number: ")

    item = {
        "name": name,
        "location": location,
        "date": date,
        "contact": contact,
        "status": "Lost"
    }

    lost_items.append(item)

    print("Lost item added successfully!")


# VIEW FOUND ITEMS

def view_found_items():

    print("\n--- FOUND ITEMS ---")

    if len(found_items) == 0:
        print("No found items available!")

    else:
        for item in found_items:

            print("Name:", item["name"])
            print("Location:", item["location"])
            print("Date:", item["date"])
            print("Contact:", item["contact"])
            print("-------------------")


# VIEW LOST ITEMS

def view_lost_items():

    print("\n--- LOST ITEMS ---")

    if len(lost_items) == 0:
        print("No lost items available!")

    else:
        for item in lost_items:

            print("Name:", item["name"])
            print("Location:", item["location"])
            print("Date:", item["date"])
            print("Contact:", item["contact"])
            print("-------------------")


# SEARCH ITEM

def search_item():

    print("\n--- SEARCH ITEM ---")

    name = input("Enter item name: ").lower()

    found = False

    for item in lost_items + found_items:

        if name == item["name"].lower():

            print("Item Found!")
            print("Name:", item["name"])
            print("Location:", item["location"])
            print("Date:", item["date"])
            print("Contact:", item["contact"])
            print("Status:", item["status"])

            found = True

    if found == False:
        print("Item not found!")


# SEARCH LOCATION

def search_location():

    print("\n--- SEARCH LOCATION ---")

    location = input("Enter location: ").lower()

    found = False

    for item in lost_items + found_items:

        if location == item["location"].lower():

            print("Item Found!")
            print("Name:", item["name"])
            print("Location:", item["location"])
            print("Status:", item["status"])

            found = True

    if found == False:
        print("No item found!")


# DELETE LOST ITEM

def delete_lost_item():

    print("\n--- DELETE LOST ITEM ---")

    if len(lost_items) == 0:
        print("No lost items available!")

    else:
        for i in range(len(lost_items)):
            print(i + 1, lost_items[i]["name"])

        number = int(input("Enter item number: "))

        if number >= 1 and number <= len(lost_items):

            lost_items.pop(number - 1)

            print("Item deleted successfully!")

        else:
            print("Invalid item number!")


# DELETE FOUND ITEM

def delete_found_item():

    print("\n--- DELETE FOUND ITEM ---")

    if len(found_items) == 0:
        print("No found items available!")

    else:
        for i in range(len(found_items)):
            print(i + 1, found_items[i]["name"])

        number = int(input("Enter item number: "))

        if number >= 1 and number <= len(found_items):

            found_items.pop(number - 1)

            print("Item deleted successfully!")

        else:
            print("Invalid item number!")


# RUN SYSTEM

user_input()
