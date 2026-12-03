"""Your tests for cart.py. Run them with: pytest -v"""

import pytest

from cart import Cart


@pytest.fixture
def catalog():
    return {
        "Gummy Bears": (399, 20),
        "Sour Worms": (250, 5),
        "Chocolate Bar": (1250, 10),
        "Lollipop": (100, 100),
        "Rock Candy": (300, 0),
    }


def test_adding_a_candy_puts_it_in_the_cart(catalog):
    cart = Cart(catalog)
    cart.add("Gummy Bears", 2)
    assert cart.items == {"Gummy Bears": 2}
    assert cart.subtotal() == 798
