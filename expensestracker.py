import csv

while True:
    print("\n===== Expense Tracker =====")
    print("1. Add Expense")
    print("2. View Expenses")
    print("3. View Total Expense")
    print("4. Exit")

    choice = input("Enter your choice: ")

    if choice == "1":
        description = input("Enter Expense Description: ")
        amount = input("Enter Amount: ")

        file = open("expenses.csv", "a", newline="")
        writer = csv.writer(file)
        writer.writerow([description, amount])
        file.close()

        print("Expense Added Successfully!")

    elif choice == "2":
        try:
            file = open("expenses.csv", "r")
            reader = csv.reader(file)

            print("\nDescription\tAmount")
            for row in reader:
                print(row[0], "\t\t", row[1])

            file.close()

        except FileNotFoundError:
            print("No expenses found!")

    elif choice == "3":
        total = 0

        try:
            file = open("expenses.csv", "r")
            reader = csv.reader(file)

            for row in reader:
                total = total + float(row[1])

            file.close()

            print("Total Expense =", total)

        except FileNotFoundError:
            print("No expenses found!")

    elif choice == "4":
        print("Thank You!")
        break

    else:
        print("Invalid Choice!")