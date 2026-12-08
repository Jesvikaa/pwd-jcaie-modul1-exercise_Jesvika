"""
=========================================
Bonus Task - Expense Tracker Application
=========================================

Congratulations!

Now it's time to combine everything you've learned.

Create a complete Expense Tracker application using the
functions you implemented in the previous tasks.

Your application should display the following menu:

========== Expense Tracker ==========

1. Add Expense
2. View Expenses
3. Calculate Total Expense
4. Search Expense
5. Save Expenses
6. Exit

Choose:

-----------------------------------------

Requirements

1. Store all expenses in a list.
2. Implement the following functions:

- add_expense(expenses)
- show_expenses(expenses)
- calculate_total(expenses)
- search_expense(expenses)
- save_expenses(expenses)

3. Use a loop so the menu keeps appearing until the user
   chooses Exit.

4. Call the appropriate function based on the user's menu choice.

5. Validate the expense category using the following options:

- Food and Beverage
- Transportation
- Payment and Installation
- Entertainment
- Others

6. Save all expenses to:

data/expenses.txt

-----------------------------------------

Example

========== Expense Tracker ==========

1. Add Expense
2. View Expenses
3. Calculate Total Expense
4. Search Expense
5. Save Expenses
6. Exit

Choose: 1

Category: Food and Beverage
Amount: 50000

Expense added successfully!

-----------------------------------------

This task combines all concepts from Week 1:

✓ Variables
✓ Data Types
✓ Collections
✓ Conditional Statements
✓ Loops
✓ Functions
✓ File Handling
"""


# answer

import os

# Daftar kategori yang valid
VALID_CATEGORIES = [
    "Food and Beverage",
    "Transportation",
    "Payment and Installation",
    "Entertainment",
    "Others",
]

# Path file: naik 1 folder dari file ini, lalu ke data/expenses.txt
BASE_DIR = os.path.dirname(os.path.abspath(__file__))
FILE_PATH = os.path.join(BASE_DIR, "..", "data", "expenses.txt")


def add_expense(expenses):
    """Meminta input kategori & amount, lalu menambahkannya ke list."""
    # Peta huruf kecil -> nama resmi, misal "others" -> "Others"
    category_map = {c.lower(): c for c in VALID_CATEGORIES}

    # Validasi kategori (tidak sensitif huruf besar/kecil)
    user_input = input("Category: ").strip().lower()
    category = category_map.get(user_input)  # None kalau tidak ditemukan

    if category is None:
        print("Invalid category!")
        print("Valid categories:", ", ".join(VALID_CATEGORIES))
        return

    # Validasi amount: harus angka dan lebih dari 0
    try:
        amount = int(input("Amount: "))
    except ValueError:
        print("Amount must be a number!")
        return

    if amount <= 0:
        print("Amount must be greater than 0!")
        return

    expenses.append({"category": category, "amount": amount})
    print("\nExpense added successfully!")


def show_expenses(expenses):
    """Menampilkan semua expense dalam bentuk tabel."""
    if not expenses:
        print("No expenses yet.")
        return

    print(f"{'No':<4}{'Category':<25}{'Amount':>7}")
    print()
    for no, expense in enumerate(expenses, start=1):
        print(f"{no:<4}{expense['category']:<25}{expense['amount']:>7}")


def calculate_total(expenses):
    """Menghitung dan mengembalikan total amount."""
    total = 0
    for expense in expenses:
        total += expense["amount"]
    return total


def search_expense(expenses):
    """Mencari dan menampilkan semua expense dengan kategori tertentu."""
    keyword = input("Enter category: ").strip()
    found = False

    for expense in expenses:
        # Bandingkan dalam huruf kecil supaya tidak sensitif huruf besar/kecil
        if expense["category"].lower() == keyword.lower():
            print(f"{expense['category']} : Rp{expense['amount']}")
            found = True

    if not found:
        print("Expense not found.")


def save_expenses(expenses):
    """Menyimpan semua expense ke data/expenses.txt."""
    with open(FILE_PATH, "w") as file:
        for expense in expenses:
            file.write(f"{expense['category']},{expense['amount']}\n")
    print("Expenses successfully saved.")


def show_menu():
    """Menampilkan menu utama."""
    print("\n========== Expense Tracker ==========\n")
    print("1. Add Expense")
    print("2. View Expenses")
    print("3. Calculate Total Expense")
    print("4. Search Expense")
    print("5. Save Expenses")
    print("6. Exit")


def main():
    """Program utama: menu terus muncul sampai user memilih Exit."""
    expenses = []

    while True:
        show_menu()
        choice = input("\nChoose: ").strip()
        print()

        if choice == "1":
            add_expense(expenses)
        elif choice == "2":
            show_expenses(expenses)
        elif choice == "3":
            print(f"Total Expense: Rp{calculate_total(expenses)}")
        elif choice == "4":
            search_expense(expenses)
        elif choice == "5":
            save_expenses(expenses)
        elif choice == "6":
            print("Goodbye!")
            break
        else:
            print("Invalid choice! Please choose 1-6.")


# Jalankan main() hanya jika file ini dieksekusi langsung
if __name__ == "__main__":
    main()