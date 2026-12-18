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


# I check that a brand new cart starts with nothing in it.
def test_a_new_cart_is_empty(catalog):
    cart = Cart(catalog)
    assert cart.items == {}


# I check that add() without a quantity adds just one unit.
def test_add_without_a_quantity_adds_one(catalog):
    cart = Cart(catalog)
    cart.add("Lollipop")
    assert cart.items == {"Lollipop": 1}


# I add the same candy twice to make sure the quantity grows
# instead of being replaced.
def test_adding_a_candy_already_in_the_cart_increases_its_quantity(catalog):
    cart = Cart(catalog)
    cart.add("Gummy Bears", 2)
    cart.add("Gummy Bears", 3)
    assert cart.items == {"Gummy Bears": 5}


# I add two different candies to see both end up in the cart.
def test_adding_different_candies_keeps_each_one(catalog):
    cart = Cart(catalog)
    cart.add("Gummy Bears", 1)
    cart.add("Sour Worms", 2)
    assert cart.items == {"Gummy Bears": 1, "Sour Worms": 2}


# The spec says the cart only reads the catalog, so I copy it
# first and check it's still the same after adding.
def test_adding_does_not_change_the_catalog(catalog):
    before = dict(catalog)
    cart = Cart(catalog)
    cart.add("Sour Worms", 5)
    assert catalog == before


# I add exactly the whole stock, which should be allowed.
def test_adding_exactly_the_stock_is_allowed(catalog):
    cart = Cart(catalog)
    cart.add("Sour Worms", 5)
    assert cart.items == {"Sour Worms": 5}


# A candy that isn't in the catalog should raise KeyError.
def test_adding_a_candy_not_in_the_catalog_raises_key_error(catalog):
    cart = Cart(catalog)
    with pytest.raises(KeyError):
        cart.add("Jelly Beans", 1)


# Zero units makes no sense, so I expect ValueError.
def test_adding_zero_raises_value_error(catalog):
    cart = Cart(catalog)
    with pytest.raises(ValueError):
        cart.add("Gummy Bears", 0)


# A negative quantity is also less than 1, so ValueError too.
def test_adding_a_negative_quantity_raises_value_error(catalog):
    cart = Cart(catalog)
    with pytest.raises(ValueError):
        cart.add("Gummy Bears", -2)


# Asking for one more than the stock in a single add should fail.
def test_adding_more_than_the_stock_raises_value_error(catalog):
    cart = Cart(catalog)
    with pytest.raises(ValueError):
        cart.add("Sour Worms", 6)


# Rock Candy has 0 in stock, so even one unit is too many.
def test_adding_a_sold_out_candy_raises_value_error(catalog):
    cart = Cart(catalog)
    with pytest.raises(ValueError):
        cart.add("Rock Candy", 1)


# The stock limit counts what's already in the cart: 3 + 3 = 6
# Sour Worms, but only 5 are in stock, so the second add should fail.
def test_adding_past_the_stock_across_two_adds_raises_value_error(catalog):
    cart = Cart(catalog)
    cart.add("Sour Worms", 3)
    with pytest.raises(ValueError):
        cart.add("Sour Worms", 3)


# When the candy is unknown AND the quantity is bad, the spec says
# KeyError wins, so I check KeyError comes out and not ValueError.
def test_unknown_candy_with_a_bad_quantity_raises_key_error_first(catalog):
    cart = Cart(catalog)
    with pytest.raises(KeyError):
        cart.add("Jelly Beans", 0)


# I add a candy, remove it, and expect the cart to be empty again.
def test_removing_a_candy_takes_it_out_of_the_cart(catalog):
    cart = Cart(catalog)
    cart.add("Gummy Bears", 2)
    cart.remove("Gummy Bears")
    assert cart.items == {}


# Removing one candy should leave the other candies alone.
def test_removing_a_candy_keeps_the_other_candies(catalog):
    cart = Cart(catalog)
    cart.add("Gummy Bears", 2)
    cart.add("Lollipop", 4)
    cart.remove("Gummy Bears")
    assert cart.items == {"Lollipop": 4}


# Lollipop is in the catalog but not in this cart, so remove
# should raise KeyError.
def test_removing_a_candy_not_in_the_cart_raises_key_error(catalog):
    cart = Cart(catalog)
    cart.add("Gummy Bears", 1)
    with pytest.raises(KeyError):
        cart.remove("Lollipop")


# Removing from an empty cart should also raise KeyError.
def test_removing_from_an_empty_cart_raises_key_error(catalog):
    cart = Cart(catalog)
    with pytest.raises(KeyError):
        cart.remove("Gummy Bears")


# If add fails on an unknown candy, the cart should be exactly
# what it was before.
def test_a_failed_add_of_an_unknown_candy_leaves_the_cart_unchanged(catalog):
    cart = Cart(catalog)
    cart.add("Gummy Bears", 2)
    with pytest.raises(KeyError):
        cart.add("Jelly Beans", 1)
    assert cart.items == {"Gummy Bears": 2}


# Same idea for a bad quantity: nothing should change.
def test_a_failed_add_of_zero_leaves_the_cart_unchanged(catalog):
    cart = Cart(catalog)
    cart.add("Gummy Bears", 2)
    with pytest.raises(ValueError):
        cart.add("Gummy Bears", 0)
    assert cart.items == {"Gummy Bears": 2}


# Going over the stock should fail and keep the 3 Sour Worms
# that were already in the cart.
def test_a_failed_add_over_the_stock_leaves_the_cart_unchanged(catalog):
    cart = Cart(catalog)
    cart.add("Sour Worms", 3)
    with pytest.raises(ValueError):
        cart.add("Sour Worms", 3)
    assert cart.items == {"Sour Worms": 3}


# A failed remove shouldn't touch what's already in the cart.
def test_a_failed_remove_leaves_the_cart_unchanged(catalog):
    cart = Cart(catalog)
    cart.add("Gummy Bears", 2)
    with pytest.raises(KeyError):
        cart.remove("Lollipop")
    assert cart.items == {"Gummy Bears": 2}


# Nothing in the cart means the subtotal is 0.
def test_the_subtotal_of_an_empty_cart_is_zero(catalog):
    cart = Cart(catalog)
    assert cart.subtotal() == 0


# 2 Gummy Bears at 399 + 3 Lollipops at 100 = 798 + 300 = 1098.
def test_the_subtotal_adds_price_times_quantity_for_every_candy(catalog):
    cart = Cart(catalog)
    cart.add("Gummy Bears", 2)
    cart.add("Lollipop", 3)
    assert cart.subtotal() == 1098


# An empty cart totals 0, with no shipping fee added.
def test_an_empty_cart_totals_zero(catalog):
    cart = Cart(catalog)
    assert cart.total() == 0


# 34 Lollipops = 3400, under 3500, so shipping 599 is added.
def test_the_total_adds_shipping_under_3500(catalog):
    cart = Cart(catalog)
    cart.add("Lollipop", 34)
    assert cart.total() == 3999


# 35 Lollipops = exactly 3500. The spec says "3500 or more"
# ships free, so the total should stay 3500.
def test_shipping_is_free_at_exactly_3500(catalog):
    cart = Cart(catalog)
    cart.add("Lollipop", 35)
    assert cart.total() == 3500


# 3 Chocolate Bars = 3750, over 3500, so no shipping.
def test_shipping_is_free_over_3500(catalog):
    cart = Cart(catalog)
    cart.add("Chocolate Bar", 3)
    assert cart.total() == 3750
