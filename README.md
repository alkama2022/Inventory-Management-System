
🏷️ Inventory Management System (Python)

A well-structured Object-Oriented Inventory Management System built in Python.
It manages items, phones, stock levels, discounts, and CSV file import/export with unit testing support.


🚀 Features

✅ Manage inventory items (name, price, quantity)
✅ Create specialized subclasses like Phone
✅ Prevent duplicate item names
✅ Apply global discounts easily
✅ Save and load inventory from CSV
✅ Calculate total stock value
✅ Run unit tests for validation
✅ Type hints and input validation for clean, reliable code


inventory_system.py   → main application logic
items.csv              → sample data file (auto-created)
README.md              → documentation


🧰 Requirements

Python 3.9 or later

Standard library modules only (csv, unittest, pathlib, typing)

No external dependencies required ✅

▶️ How to Run

Run the main script:

python inventory_system.py


🧪 Example Output

Inventory(items=2)
Total stock value: $15999.85
Items after loading from CSV: [Item('Laptop', 999.99, 5), Phone('iPhone', 1099.99, 10, 2)]


📊 CSV File Example

| name   | price   | quantity |
| ------ | ------- | -------- |
| Laptop | 999.99  | 5        |
| iPhone | 1099.99 | 10       |


🧑‍💻 Author

Alkama Umar Liman
Information Technology Specialist | Python Developer | Tech Innovator