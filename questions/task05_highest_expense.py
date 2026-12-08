"""
=========================================
Task 5 - Highest Expense
=========================================

Using the following data:

expenses = [
    {"category": "Food and Beverage", "amount": 50000},
    {"category": "Transportation", "amount": 20000},
    {"category": "Entertainment", "amount": 100000},
]

Find the expense with the highest amount.

Expected output:

Highest Expense

Category : Entertainment
Amount   : Rp100000
"""

expenses = [
    {"category": "Food and Beverage", "amount": 50000},
    {"category": "Transportation", "amount": 20000},
    {"category": "Entertainment", "amount": 100000},
]

# Write your solution below


# Anggap expense pertama sebagai yang tertinggi sementara
highest = expenses[0]

# Bandingkan dengan setiap expense di list
for expense in expenses:
    # Kalau amount expense ini lebih besar, jadikan dia yang tertinggi
    if expense["amount"] > highest["amount"]:
        highest = expense

# Tampilkan hasil sesuai format di soal
print("Highest Expense")
print()
print(f"Category : {highest['category']}")
print(f"Amount   : Rp{highest['amount']}")