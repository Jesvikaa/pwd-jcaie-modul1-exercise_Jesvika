"""
=========================================
Task 7 - Functions
=========================================

Using the following data:

expenses = [
    {"category": "Food and Beverage", "amount": 50000},
    {"category": "Transportation", "amount": 20000},
    {"category": "Entertainment", "amount": 100000},
]

Refactor your code by creating the following functions.

Required functions:

- show_expenses(expenses)
- calculate_total(expenses)
- highest_expense(expenses)

Call all functions in your program and display their outputs.
"""

expenses = [
    {"category": "Food and Beverage", "amount": 50000},
    {"category": "Transportation", "amount": 20000},
    {"category": "Entertainment", "amount": 100000},
]

# Write your solution below


def show_expenses(expenses):
    """Menampilkan semua expense dalam bentuk tabel."""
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


def highest_expense(expenses):
    """Mencari dan mengembalikan expense dengan amount terbesar."""
    highest = expenses[0]
    for expense in expenses:
        if expense["amount"] > highest["amount"]:
            highest = expense
    return highest


# ===== Program utama: panggil semua fungsi =====
show_expenses(expenses)
print()

total = calculate_total(expenses)
print(f"Total Expense: Rp{total}")
print()

highest = highest_expense(expenses)
print("Highest Expense")
print()
print(f"Category : {highest['category']}")
print(f"Amount   : Rp{highest['amount']}")