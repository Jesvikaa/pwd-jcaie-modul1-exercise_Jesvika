"""
=========================================
Task 8 - Save Expenses to File
=========================================

Using the following data:

expenses = [
    {"category": "Food and Beverage", "amount": 50000},
    {"category": "Transportation", "amount": 20000},
    {"category": "Entertainment", "amount": 100000},
]

Save all expenses into the following file:

data/expenses.txt

One expense per line.

Example file content:

Food and Beverage,50000
Transportation,20000
Entertainment,100000

After saving the data, display:

Expenses successfully saved.
"""


import os     # memanggil modul bawaan Python untuk urusan path


expenses = [
    {"category": "Food and Beverage", "amount": 50000},
    {"category": "Transportation", "amount": 20000},
    {"category": "Entertainment", "amount": 100000},
]

# Write your solution below


# Tentukan lokasi file: folder tempat file .py ini, naik 1 folder, lalu masuk data/
base_dir = os.path.dirname(os.path.abspath(__file__))
file_path = os.path.join(base_dir, "..", "data", "expenses.txt")

# Buka file dalam mode tulis ("w"), otomatis ditutup setelah blok with selesai
with open(file_path, "w") as file:
    # Tulis setiap expense sebagai satu baris
    for expense in expenses:
        file.write(f"{expense['category']},{expense['amount']}\n")

# Beri tahu user bahwa proses simpan berhasil
print("Expenses successfully saved.")