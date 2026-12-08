"""
=========================================
Task 3 - Display Expenses
=========================================

Using the following data:

expenses = [
    {"category": "Food and Beverage", "amount": 50000},
    {"category": "Transportation", "amount": 20000},
    {"category": "Entertainment", "amount": 100000},
]

Display all expenses in a readable format.

Expected output:

No  Category                  Amount

1   Food and Beverage         50000
2   Transportation            20000
3   Entertainment            100000
"""

expenses = [
    {"category": "Food and Beverage", "amount": 50000},
    {"category": "Transportation", "amount": 20000},
    {"category": "Entertainment", "amount": 100000},
]

# Write your solution below

# Cetak judul kolom (header) dengan lebar kolom tetap
print(f"{'No':<4}{'Category':<25}{'Amount':>7}")
print()

# Loop setiap expense, enumerate memberi nomor urut mulai dari 1
for no, expense in enumerate(expenses, start=1):
    # Ambil nilai dari dictionary berdasarkan key-nya
    category = expense["category"]
    amount = expense["amount"]

    # Cetak satu baris: No rata kiri 4, Category rata kiri 25, Amount rata kanan 7
    print(f"{no:<4}{category:<25}{amount:>7}")