"""
=========================================
Task 4 - Calculate Total Expense
=========================================

Using the following data:

expenses = [
    {"category": "Food and Beverage", "amount": 50000},
    {"category": "Transportation", "amount": 20000},
    {"category": "Entertainment", "amount": 100000},
]

Calculate the total amount of all expenses.

Expected output:

Total Expense: Rp170000
"""

expenses = [
    {"category": "Food and Beverage", "amount": 50000},
    {"category": "Transportation", "amount": 20000},
    {"category": "Entertainment", "amount": 100000},
]

# Write your solution below

# Siapkan variabel penampung total, mulai dari 0
total = 0

# Loop setiap expense di dalam list
for expense in expenses:
        total += expense["amount"]    # Tambahkan amount expense ini ke total

# Tampilkan hasil sesuai format di soal
print(f"Total Expense: Rp{total}")