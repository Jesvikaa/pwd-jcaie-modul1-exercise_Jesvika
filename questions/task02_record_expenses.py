"""
=========================================
Task 2 - Record Expenses
=========================================

Create a program that asks the user to enter
5 expenses.

Each expense consists of:

- Category
- Amount

Store all expenses inside a list of dictionaries.

Example:

expenses = [
    {
        "category": "Food and Beverage",
        "amount": 50000
    }
]
"""

# Write your solution below

# Siapkan list kosong untuk menampung semua pengeluaran
expenses = []

# Loop sebanyak 5 kali, karena soal meminta 5 pengeluaran
for i in range(5):
    print(f"\nExpense {i + 1}")

    # Minta input kategori, .strip() membuang spasi di awal/akhir
    category = input("Category: ").strip()

    # Minta input jumlah, ubah dari string ke integer dengan int()
    amount = int(input("Amount: "))

    # Bungkus kategori dan jumlah menjadi satu dictionary
    expense = {
        "category": category,
        "amount": amount,
    }

    # Tambahkan dictionary tersebut ke dalam list
    expenses.append(expense)

# Tampilkan isi list untuk memastikan data tersimpan
print("\nAll expenses:")
print(expenses)