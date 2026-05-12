import pandas as pd
import matplotlib.pyplot as plt
import os

FILE_NAME = "expenses.csv"

# Create CSV file if it does not exist
if not os.path.exists(FILE_NAME):
    df = pd.DataFrame(columns=["Type", "Category", "Amount", "Date"])
    df.to_csv(FILE_NAME, index=False)


def add_income():
    amount = float(input("Enter income amount: "))
    date = input("Enter date (YYYY-MM-DD): ")

    new_data = pd.DataFrame([{
        "Type": "Income",
        "Category": "Salary",
        "Amount": amount,
        "Date": date
    }])

    new_data.to_csv(FILE_NAME, mode='a', header=False, index=False)

    print("Income added successfully!\n")


def add_expense():
    category = input("Enter expense category: ")
    amount = float(input("Enter expense amount: "))
    date = input("Enter date (YYYY-MM-DD): ")

    new_data = pd.DataFrame([{
        "Type": "Expense",
        "Category": category,
        "Amount": amount,
        "Date": date
    }])

    new_data.to_csv(FILE_NAME, mode='a', header=False, index=False)

    print("Expense added successfully!\n")


def view_data():
    df = pd.read_csv(FILE_NAME)

    if df.empty:
        print("No data available.\n")
    else:
        print("\n----- Expense Data -----")
        print(df)
        print()


def show_summary():
    df = pd.read_csv(FILE_NAME)

    income = df[df["Type"] == "Income"]["Amount"].sum()
    expenses = df[df["Type"] == "Expense"]["Amount"].sum()
    savings = income - expenses

    print("\n----- Financial Summary -----")
    print(f"Total Income: ${income}")
    print(f"Total Expenses: ${expenses}")
    print(f"Total Savings: ${savings}\n")

    category_summary = df[df["Type"] == "Expense"].groupby("Category")["Amount"].sum()

    if not category_summary.empty:
        print("Expenses by Category:")
        print(category_summary)
        print()


def show_chart():
    df = pd.read_csv(FILE_NAME)

    category_summary = df[df["Type"] == "Expense"].groupby("Category")["Amount"].sum()

    if category_summary.empty:
        print("No expense data to display.\n")
        return

    category_summary.plot(kind='bar')

    plt.title("Expenses by Category")
    plt.xlabel("Category")
    plt.ylabel("Amount")
    plt.tight_layout()

    plt.show()


while True:
    print("===== PERSONAL EXPENSE TRACKER =====")
    print("1. Add Income")
    print("2. Add Expense")
    print("3. View All Data")
    print("4. View Summary")
    print("5. Show Expense Chart")
    print("6. Exit")

    choice = input("Enter your choice: ")

    if choice == "1":
        add_income()

    elif choice == "2":
        add_expense()

    elif choice == "3":
        view_data()

    elif choice == "4":
        show_summary()

    elif choice == "5":
        show_chart()

    elif choice == "6":
        print("Program closed.")
        break

    else:
        print("Invalid choice. Try again.\n")