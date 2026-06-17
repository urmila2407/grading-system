import random

expenses = []

categories = ["Food", "Travel", "Shopping", "Entertainment", "Bills"]

while True:
    print("\n--- Expense Tracker ---")
    print("1. Add Expense")
    print("2. Add Random Expense")
    print("3. View Expenses")
    print("4. Show Total")
    print("5. Exit")

    choice = input("Enter your choice: ")

    if choice == "1":
        category = input("Enter category: ")
        amount = float(input("Enter amount: "))
        expenses.append((category, amount))
        print("Expense added successfully!")

    elif choice == "2":
        category = random.choice(categories)
        amount = random.randint(100, 1000)

        expenses.append((category, amount))
        print(f"Random Expense Added: {category} - ₹{amount}")

    elif choice == "3":
        print("\nExpenses:")
        for category, amount in expenses:
            print(f"{category}: ₹{amount}")

    elif choice == "4":
        total = 0
        for category, amount in expenses:
            total += amount
        print("Total Expense: ₹", total)

    elif choice == "5":
        print("Thank you for using Expense Tracker!")
        break

    else:
        print("Invalid choice!")