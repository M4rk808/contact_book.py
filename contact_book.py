import csv
import os

FILENAME = "contacts.csv"
FIELDNAMES = ["Name", "Phone", "Email"]


def load_contacts():
    contacts = []
    if os.path.exists(FILENAME):
        with open(FILENAME, newline="", encoding="utf-8") as f:
            reader = csv.DictReader(f)
            for row in reader:
                contacts.append(row)
    return contacts


def save_contacts(contacts):
    with open(FILENAME, "w", newline="", encoding="utf-8") as f:
        writer = csv.DictWriter(f, fieldnames=FIELDNAMES)
        writer.writeheader()
        writer.writerows(contacts)


def add_contact(contacts):
    name = input("Enter Name: ").strip()
    phone = input("Enter Phone: ").strip()
    email = input("Enter Email: ").strip()
    contacts.append({"Name": name, "Phone": phone, "Email": email})
    save_contacts(contacts)
    print("Contact saved to contacts.csv")


def view_contacts(contacts):
    if not contacts:
        print("No contacts found.")
        return
    print("\n--- Contact List ---")
    for i, contact in enumerate(contacts, start=1):
        print(f"{i}. {contact['Name']} | {contact['Phone']} | {contact['Email']}")
    print()


def update_contact(contacts):
    view_contacts(contacts)
    if not contacts:
        return
    try:
        num = int(input("Enter the contact number to update: "))
        if num < 1 or num > len(contacts):
            print("Invalid contact number.")
            return
        index = num - 1
        name = input("Enter new Name: ").strip()
        phone = input("Enter new Phone: ").strip()
        email = input("Enter new Email: ").strip()
        contacts[index] = {"Name": name, "Phone": phone, "Email": email}
        save_contacts(contacts)
        print("Contact updated successfully!")
    except ValueError:
        print("Invalid input. Please enter a number.")


def delete_contact(contacts):
    view_contacts(contacts)
    if not contacts:
        return
    try:
        num = int(input("Enter the contact number to delete: "))
        if num < 1 or num > len(contacts):
            print("Invalid contact number.")
            return
        contacts.pop(num - 1)
        save_contacts(contacts)
        print("Contact deleted successfully!")
    except ValueError:
        print("Invalid input. Please enter a number.")


def show_menu():
    print("\nContact Book Organizer")
    print("1. Add Contact")
    print("2. View Contacts")
    print("3. Update Contact")
    print("4. Delete Contact")
    print("5. Exit")


def main():
    contacts = load_contacts()

    while True:
        show_menu()
        choice = input("Choose an option: ").strip()

        if choice == "1":
            add_contact(contacts)
        elif choice == "2":
            view_contacts(contacts)
        elif choice == "3":
            update_contact(contacts)
        elif choice == "4":
            delete_contact(contacts)
        elif choice == "5":
            print("Goodbye!")
            break
        else:
            print("Invalid option. Please enter a number from 1 to 5.")


if __name__ == "__main__":
    main()