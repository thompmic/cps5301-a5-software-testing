"""Shopping cart for Keanu's Candy Store.

All money amounts are integers in cents: 399 means $3.99.
"""

FREE_SHIPPING_MINIMUM = 3500
SHIPPING_FEE = 599


class Cart:
    """A customer's cart. The catalog maps each candy name to (price, stock)."""

    def __init__(self, catalog):
        self.catalog = catalog
        self.items = {}

    def add(self, name, quantity=1):
        """Add quantity units of a candy to the cart."""
        if name not in self.catalog:
            raise KeyError(name)
        if quantity < 1:
            raise ValueError("quantity must be at least 1")
        stock = self.catalog[name][1]
        if quantity > stock:
            raise ValueError("not enough stock")
        self.items[name] = self.items.get(name, 0) + quantity

    def remove(self, name):
        """Take a candy out of the cart."""
        if name not in self.items:
            raise KeyError(name)
        del self.items[name]

    def subtotal(self):
        """Price times quantity, summed over the cart."""
        return sum(self.catalog[name][0] * qty for name, qty in self.items.items())

    def total(self):
        """What the customer pays: the subtotal plus shipping."""
        if not self.items:
            return 0
        subtotal = self.subtotal()
        if subtotal > FREE_SHIPPING_MINIMUM:
            return subtotal
        return subtotal + SHIPPING_FEE
