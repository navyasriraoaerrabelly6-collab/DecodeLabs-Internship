expenses = []

while True:
    print("\n===== EXPENSE TRACKER =====")
    print("1. Add Expense")
    print("2. View Expenses")
    print("3. View Total Spent")
    print("4. Exit")

    choice = input("Enter your choice: ")

    if choice == "1":
        amount = float(input("Enter expense amount: "))
        expenses.append(amount)
        print("Expense added successfully!")

    elif choice == "2":
        print("\n--- Expense List ---")
        if len(expenses) == 0:
            print("No expenses recorded.")
        else:
            for i in range(len(expenses)):
                print(f"{i+1}. ₹{expenses[i]}")

    elif choice == "3":
        total = sum(expenses)
        print(f"Total Spent: ₹{total}")

    elif choice == "4":
        print("Thank you for using Expense Tracker!")
        break

    else:
        print("Invalid choice!")