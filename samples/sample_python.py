"""
Shopping Cart Module
A realistic example with multiple branches, edge cases, and error handling.
Great for both Black Box and White Box testing.
"""


class Product:
    def __init__(self, name: str, price: float, stock: int = 0):
        if not name or not name.strip():
            raise ValueError("Product name cannot be empty")
        if price < 0:
            raise ValueError("Price cannot be negative")
        if stock < 0:
            raise ValueError("Stock cannot be negative")
        self.name = name.strip()
        self.price = round(price, 2)
        self.stock = stock


class ShoppingCart:
    TAX_RATE = 0.08
    FREE_SHIPPING_THRESHOLD = 50.0
    SHIPPING_FEE = 5.99
    MAX_QUANTITY_PER_ITEM = 10

    def __init__(self):
        self.items = {}       # {product_name: {"product": Product, "quantity": int}}
        self.discount_code = None

    def add_item(self, product: Product, quantity: int = 1) -> str:
        """Add a product to the cart."""
        if not isinstance(product, Product):
            raise TypeError("Expected a Product instance")
        if quantity <= 0:
            raise ValueError("Quantity must be positive")
        if quantity > product.stock:
            raise ValueError(f"Not enough stock. Available: {product.stock}")

        current_qty = self.items.get(product.name, {}).get("quantity", 0)
        new_qty = current_qty + quantity

        if new_qty > self.MAX_QUANTITY_PER_ITEM:
            raise ValueError(f"Cannot add more than {self.MAX_QUANTITY_PER_ITEM} of one item")

        self.items[product.name] = {"product": product, "quantity": new_qty}
        return f"Added {quantity}x {product.name}"

    def remove_item(self, product_name: str, quantity: int = None) -> str:
        """Remove a product from the cart. If quantity is None, remove all."""
        if product_name not in self.items:
            raise KeyError(f"'{product_name}' not found in cart")

        if quantity is None:
            del self.items[product_name]
            return f"Removed all {product_name}"

        if quantity <= 0:
            raise ValueError("Quantity must be positive")

        current = self.items[product_name]["quantity"]
        if quantity >= current:
            del self.items[product_name]
            return f"Removed all {product_name}"

        self.items[product_name]["quantity"] -= quantity
        return f"Removed {quantity}x {product_name}"

    def apply_discount(self, code: str) -> float:
        """Apply a discount code. Returns discount percentage."""
        discounts = {
            "SAVE10": 0.10,
            "SAVE20": 0.20,
            "HALFOFF": 0.50,
        }
        code = code.strip().upper()
        if code not in discounts:
            raise ValueError(f"Invalid discount code: {code}")
        self.discount_code = code
        return discounts[code]

    def get_subtotal(self) -> float:
        """Calculate subtotal before tax and shipping."""
        total = 0.0
        for entry in self.items.values():
            total += entry["product"].price * entry["quantity"]
        return round(total, 2)

    def get_total(self) -> dict:
        """Calculate final total with tax, discount, and shipping."""
        subtotal = self.get_subtotal()

        # Apply discount
        discount_amount = 0.0
        if self.discount_code:
            rates = {"SAVE10": 0.10, "SAVE20": 0.20, "HALFOFF": 0.50}
            discount_amount = round(subtotal * rates.get(self.discount_code, 0), 2)

        after_discount = subtotal - discount_amount

        # Tax
        tax = round(after_discount * self.TAX_RATE, 2)

        # Shipping
        shipping = 0.0 if after_discount >= self.FREE_SHIPPING_THRESHOLD else self.SHIPPING_FEE

        total = round(after_discount + tax + shipping, 2)

        return {
            "subtotal": subtotal,
            "discount": discount_amount,
            "tax": tax,
            "shipping": shipping,
            "total": total,
            "item_count": sum(e["quantity"] for e in self.items.values()),
        }
