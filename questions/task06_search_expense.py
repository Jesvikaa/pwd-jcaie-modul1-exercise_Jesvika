"""
=========================================
Task 6 - Search Expense
=========================================

Using the following data:

expenses = [
    {"category": "Food and Beverage", "amount": 50000},
    {"category": "Transportation", "amount": 20000},
    {"category": "Entertainment", "amount": 100000},
    {"category": "Food and Beverage", "amount": 30000},
]

Ask the user to enter a category.

Display all matching expenses.

Example:

Input:
Food and Beverage

Output:

Food and Beverage : Rp50000
Food and Beverage : Rp30000

If no expense is found, display:

Expense not found.
"""

expenses = [
    {"category": "Food and Beverage", "amount": 50000},
    {"category": "Transportation", "amount": 20000},
    {"category": "Entertainment", "amount": 100000},
    {"category": "Food and Beverage", "amount": 30000},
]

# Write your solution below

# Minta user memasukkan kategori yang dicari
keyword = input("Enter category: ").strip()

# Flag penanda: apakah ada expense yang cocok?
found = False

# Cek setiap expense satu per satu
for expense in expenses:
    # Kalau kategorinya sama dengan yang dicari, tampilkan
    if expense["category"] == keyword:
        print(f"{expense['category']} : Rp{expense['amount']}")
        found = True  # tandai bahwa minimal ada 1 yang cocok

# Setelah loop selesai, kalau tidak ada yang cocok sama sekali
if not found:
    print("Expense not found.")