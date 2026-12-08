"""
=========================================
Task 1 - Expense Category Validation
=========================================

Create a program that asks the user to enter
an expense category.

Valid categories:

- Food and Beverage
- Transportation
- Payment and Installation
- Entertainment
- Others

If the category is valid, display:

Category accepted.

Otherwise display:

Invalid category!
"""

# Write your solution below

# List of valid expense categories
valid_categories = [
    "Food and Beverage",
    "Transportation",
    "Payment and Installation",
    "Entertainment",
    "Others",
]

# Ask the user to enter a category
# .strip() removes extra spaces at the beginning and end of the input
category = input("Enter expense category: ").strip()

# Check whether the input is in the list of valid categories
if category in valid_categories:
    print("Category accepted.")
else:
    print("Invalid category!")