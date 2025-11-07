
import csv
from pathlib import Path
from typing import List, Optional
import unittest

class Item:
    """A base class for managing inventory items."""
    pay_rate: float = 0.8  # 20% discount
    all: List['Item'] = []  # Collection of all items

    def __init__(self, name: str, price: float, quantity: int = 0):
        """Initialize an Item instance.

        Args:
            name: Name of the item (str).
            price: Price of the item (float, non-negative).
            quantity: Quantity of the item (int, non-negative).

        Raises:
            ValueError: If validation fails.
        """
        # Validate inputs
        if not isinstance(name, str) or not name.strip():
            raise ValueError("Name must be a non-empty string")
        if name in [item.name for item in self.all]:
            raise ValueError(f"Item with name '{name}' already exists")
        if not isinstance(price, (int, float)) or price < 0:
            raise ValueError("Price must be a non-negative number")
        if not isinstance(quantity, int) or quantity < 0:
            raise ValueError("Quantity must be a non-negative integer")

        self.__name = name
        self.price = float(price)
        self.quantity = quantity
        Item.all.append(self)

    @property
    def name(self) -> str:
        """Get the item name."""
        return self.__name

    @name.setter
    def name(self, value: str) -> None:
        """Set the item name, ensuring uniqueness.

        Args:
            value: New name for the item.

        Raises:
            ValueError: If the name is invalid or already exists.
        """
        if not isinstance(value, str) or not value.strip():
            raise ValueError("Name must be a non-empty string")
        if value in [item.name for item in self.all if item is not self]:
            raise ValueError(f"Item with name '{value}' already exists")
        self.__name = value

    def calculate_total_price(self) -> float:
        """Calculate the total price of the item (price * quantity).

        Returns:
            Total price as a float.
        """
        return self.price * self.quantity

    def apply_discount(self) -> float:
        """Calculate the discounted price without modifying the original price.

        Returns:
            Discounted price as a float.
        """
        return self.price * self.pay_rate

    @classmethod
    def instantiate_from_csv(cls, file_path: str = "items.csv") -> None:
        """Create Item instances from a CSV file.

        Args:
            file_path: Path to the CSV file (default: 'items.csv').

        Raises:
            FileNotFoundError: If the CSV file is not found.
            ValueError: If the CSV is malformed or contains invalid data.
        """
        try:
            with open(file_path, 'r', newline='') as f:
                reader = csv.DictReader(f)
                required_columns = {'name', 'price', 'quantity'}
                if not required_columns.issubset(reader.fieldnames):
                    raise ValueError("CSV missing required columns: name, price, quantity")

                for item in reader:
                    try:
                        cls(
                            name=item['name'],
                            price=float(item['price']),
                            quantity=int(item['quantity'])
                        )
                    except (ValueError, KeyError) as e:
                        print(f"Error processing item {item}: {e}")
        except FileNotFoundError:
            raise FileNotFoundError(f"CSV file not found: {file_path}")
        except Exception as e:
            raise ValueError(f"Error reading CSV: {e}")

    @classmethod
    def save_to_csv(cls, file_path: str = "items.csv") -> None:
        """Save all items to a CSV file.

        Args:
            file_path: Path to save the CSV file (default: 'items.csv').
        """
        try:
            with open(file_path, 'w', newline='') as f:
                writer = csv.DictWriter(f, fieldnames=['name', 'price', 'quantity'])
                writer.writeheader()
                for item in cls.all:
                    writer.writerow({
                        'name': item.name,
                        'price': item.price,
                        'quantity': item.quantity
                    })
        except Exception as e:
            raise ValueError(f"Error saving to CSV: {e}")

    @classmethod
    def get_by_type(cls, item_type: type) -> List['Item']:
        """Get all items of a specific type.

        Args:
            item_type: The class type to filter (e.g., Item, Phone).

        Returns:
            List of items matching the specified type.
        """
        return [item for item in cls.all if isinstance(item, item_type)]

    @classmethod
    def get_total_stock_value(cls) -> float:
        """Calculate the total stock value of all items.

        Returns:
            Total stock value as a float.
        """
        return sum(item.calculate_total_price() for item in cls.all)

    @staticmethod
    def is_integer(num: any) -> bool:
        """Check if a number is effectively an integer.

        Args:
            num: Number to check.

        Returns:
            True if the number is an integer or a float with no decimal part.
        """
        if isinstance(num, float):
            return num.is_integer()
        return isinstance(num, int)

    def __repr__(self) -> str:
        """String representation of the item."""
        return f"{self.__class__.__name__}('{self.name}', {self.price}, {self.quantity})"


class Phone(Item):
    """A subclass of Item for managing phones with broken units."""
    def __init__(self, name: str, price: float, quantity: int = 0, broken_phones: int = 0):
        """Initialize a Phone instance.

        Args:
            name: Name of the phone (str).
            price: Price of the phone (float, non-negative).
            quantity: Total quantity of phones (int, non-negative).
            broken_phones: Number of broken phones (int, non-negative, <= quantity).

        Raises:
            ValueError: If validation fails.
        """
        super().__init__(name, price, quantity)
        if not isinstance(broken_phones, int) or broken_phones < 0:
            raise ValueError("Broken phones must be a non-negative integer")
        if broken_phones > quantity:
            raise ValueError("Broken phones cannot exceed total quantity")
        self.broken_phones = broken_phones

    def calculate_working_phones(self) -> int:
        """Calculate the number of working phones.

        Returns:
            Number of working phones (quantity - broken_phones).
        """
        return self.quantity - self.broken_phones

    def __repr__(self) -> str:
        """String representation of the phone."""
        return f"{self.__class__.__name__}('{self.name}', {self.price}, {self.quantity}, {self.broken_phones})"


class Inventory:
    """A class to manage a collection of items."""
    def __init__(self):
        """Initialize an empty inventory."""
        self.items = Item.all  # Reference to Item.all

    def add_item(self, item: Item) -> None:
        """Add an item to the inventory.

        Args:
            item: Item or Phone instance to add.
        """
        if item not in self.items:
            self.items.append(item)

    def remove_item(self, name: str) -> None:
        """Remove an item by name.

        Args:
            name: Name of the item to remove.

        Raises:
            ValueError: If the item is not found.
        """
        for item in self.items:
            if item.name == name:
                self.items.remove(item)
                return
        raise ValueError(f"Item '{name}' not found")

    def apply_discount_to_all(self) -> None:
        """Apply discount to all items' prices."""
        for item in self.items:
            item.price = item.apply_discount()

    def get_items_by_quantity(self, min_quantity: int) -> List[Item]:
        """Get items with quantity above a threshold.

        Args:
            min_quantity: Minimum quantity threshold.

        Returns:
            List of items with quantity >= min_quantity.
        """
        return [item for item in self.items if item.quantity >= min_quantity]

    def __repr__(self) -> str:
        """String representation of the inventory."""
        return f"Inventory(items={len(self.items)})"


class TestItem(unittest.TestCase):
    """Unit tests for Item and Phone classes."""
    def setUp(self):
        """Reset the all list before each test."""
        Item.all = []

    def test_item_creation(self):
        """Test basic item creation."""
        item = Item("Laptop", 999.99, 5)
        self.assertEqual(item.name, "Laptop")
        self.assertEqual(item.price, 999.99)
        self.assertEqual(item.quantity, 5)
        self.assertEqual(len(Item.all), 1)

    def test_phone_creation(self):
        """Test phone creation with broken phones."""
        phone = Phone("iPhone", 999.99, 10, 2)
        self.assertEqual(phone.name, "iPhone")
        self.assertEqual(phone.broken_phones, 2)
        self.assertEqual(phone.calculate_working_phones(), 8)

    def test_invalid_price(self):
        """Test that negative price raises ValueError."""
        with self.assertRaises(ValueError):
            Item("Invalid", -10, 5)

    def test_invalid_quantity(self):
        """Test that negative quantity raises ValueError."""
        with self.assertRaises(ValueError):
            Item("Invalid", 100, -5)

    def test_duplicate_name(self):
        """Test that duplicate item names raise ValueError."""
        Item("TestItem", 100, 5)
        with self.assertRaises(ValueError):
            Item("TestItem", 200, 10)

    def test_apply_discount(self):
        """Test that discount is applied correctly."""
        item = Item("TestItem", 100, 5)
        self.assertEqual(item.apply_discount(), 80.0)
        self.assertEqual(item.price, 100.0)  # Original price unchanged


if __name__ == '__main__':
    # Example usage
    try:
        # Create sample items
        item = Item("Laptop", 999.99, 5)
        phone = Phone("iPhone", 1099.99, 10, 2)
        
        # Create inventory and add items
        inventory = Inventory()
        inventory.add_item(item)
        inventory.add_item(phone)
        
        # Print inventory
        print(inventory)
        print(f"Total stock value: ${Item.get_total_stock_value():.2f}")
        
        # Save to CSV
        Item.save_to_csv("items.csv")
        
        # Clear items and load from CSV
        Item.all = []
        Item.instantiate_from_csv("items.csv")
        print(f"Items after loading from CSV: {Item.all}")
        
        # Run unit tests
        unittest.main(argv=[''], exit=False)
    except Exception as e:
        print(f"Error: {e}")