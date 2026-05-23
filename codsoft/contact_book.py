import json
import os

FILE_NAME = "contacts.json"

# Load contacts
def load_contacts():
    if os.path.exists(FILE_NAME):
        with open(FILE_NAME, "r") as file:
            return json.load(file)
    return []

# Save contacts
def save_contacts(contacts):
    with open(FILE_NAME, "w") as file:
        json.dump(contacts, file)

# Add contact
def add_contact(contacts):
    name = input("Enter name: ")
    phone = input("Enter phone: ")
    email = input("Enter email: ")
    address = input("Enter address: ")

    contacts.append({
        "name": name,
        "phone": phone,
        "email": email,
        "address": address
    })

    print("Contact added successfully!")

# View contacts
def view_contacts(contacts):
    if not contacts:
        print("No contacts found")
        return

    for i, c in enumerate(contacts):
        print(f"\n{i+1}. {c['name']} - {c['phone']}")

# Search contact
def search_contact(contacts):
    key = input("Enter name or phone to search: ")

    for c in contacts:
        if key.lower() in c["name"].lower() or key in c["phone"]:
            print("\nFound Contact:")
            print(c)
            return

    print("Contact not found")

# Update contact
def update_contact(contacts):
    name = input("Enter name to update: ")

    for c in contacts:
        if c["name"].lower() == name.lower():
            c["phone"] = input("New phone: ")
            c["email"] = input("New email: ")
            c["address"] = input("New address: ")
            print("Contact updated!")
            return

    print("Contact not found")

# Delete contact
def delete_contact(contacts):
    name = input("Enter name to delete: ")

    for c in contacts:
        if c["name"].lower() == name.lower():
            contacts.remove(c)
            print("Contact deleted!")
            return

    print("Contact not found")

# Main menu
def main():
    contacts = load_contacts()

    while True:
        print("\n===== CONTACT BOOK =====")
        print("1. Add Contact")
        print("2. View Contacts")
        print("3. Search Contact")
        print("4. Update Contact")
        print("5. Delete Contact")
        print("6. Exit")

        choice = input("Enter choice: ")

        if choice == "1":
            add_contact(contacts)
        elif choice == "2":
            view_contacts(contacts)
        elif choice == "3":
            search_contact(contacts)
        elif choice == "4":
            update_contact(contacts)
        elif choice == "5":
            delete_contact(contacts)
        elif choice == "6":
            save_contacts(contacts)
            print("Goodbye!")
            break
        else:
            print("Invalid choice")

        save_contacts(contacts)

if __name__ == "__main__":
    main()
    