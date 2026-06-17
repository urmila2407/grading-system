import random

contacts = {}

sample_names = ["Rahul", "Priya", "Amit", "Neha", "Rohan"]
digits = "0123456789"

while True:
    print("\n--- Contact Book ---")
    print("1. Add Contact")
    print("2. View Contacts")
    print("3. Generate Random Contact")
    print("4. Exit")

    choice = input("Enter your choice: ")

    if choice == "1":
        name = input("Enter Name: ")
        phone = input("Enter Phone Number: ")
        contacts[name] = phone
        print("Contact added successfully!")

    elif choice == "2":
        if contacts:
            print("\nContacts:")
            for name, phone in contacts.items():
                print(name, "-", phone)
        else:
            print("No contacts found!")

    elif choice == "3":
        name = random.choice(sample_names)

        phone = ""
        for i in range(10):
            phone += random.choice(digits)

        contacts[name] = phone
        print("Random Contact Added:")
        print(name, "-", phone)

    elif choice == "4":
        print("Thank you for using Contact Book!")
        break

    else:
        print("Invalid choice. Try again.")