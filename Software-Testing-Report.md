# Software Testing Report: Keanu's Candy cart

Michael Thompson (@thompmic), CPS-5301 Assignment 5

## What I tested

I wrote 28 pytest tests in `test_cart.py` (27 of mine plus the example test). They check
`cart.py` against every rule in the specification, error cases included. Each test checks
one behavior and is named after it.

| Spec rule | Tests |
| --- | --- |
| `Cart(catalog)` starts empty and never changes the catalog | `test_a_new_cart_is_empty`, `test_adding_does_not_change_the_catalog` |
| `add` adds units, defaults to 1, and increases a candy already in the cart | `test_adding_a_candy_puts_it_in_the_cart`, `test_add_without_a_quantity_adds_one`, `test_adding_a_candy_already_in_the_cart_increases_its_quantity`, `test_adding_different_candies_keeps_each_one`, `test_adding_exactly_the_stock_is_allowed` |
| `add` raises `KeyError` for a candy not in the catalog | `test_adding_a_candy_not_in_the_catalog_raises_key_error` |
| `add` raises `ValueError` when quantity is less than 1 | `test_adding_zero_raises_value_error`, `test_adding_a_negative_quantity_raises_value_error` |
| `add` raises `ValueError` when the cart would hold more than the stock | `test_adding_more_than_the_stock_raises_value_error`, `test_adding_a_sold_out_candy_raises_value_error`, `test_adding_past_the_stock_across_two_adds_raises_value_error` |
| `KeyError` comes first when both errors apply | `test_unknown_candy_with_a_bad_quantity_raises_key_error_first` |
| `remove` takes a candy out, and raises `KeyError` for a candy not in the cart | `test_removing_a_candy_takes_it_out_of_the_cart`, `test_removing_a_candy_keeps_the_other_candies`, `test_removing_a_candy_not_in_the_cart_raises_key_error`, `test_removing_from_an_empty_cart_raises_key_error` |
| When a method raises an error, the cart does not change | `test_a_failed_add_of_an_unknown_candy_leaves_the_cart_unchanged`, `test_a_failed_add_of_zero_leaves_the_cart_unchanged`, `test_a_failed_add_over_the_stock_leaves_the_cart_unchanged`, `test_a_failed_remove_leaves_the_cart_unchanged` |
| `subtotal()` sums price times quantity | `test_the_subtotal_of_an_empty_cart_is_zero`, `test_the_subtotal_adds_price_times_quantity_for_every_candy` |
| `total()` adds 599 shipping under 3500, free at 3500 or more, empty cart is 0 | `test_an_empty_cart_totals_zero`, `test_the_total_adds_shipping_under_3500`, `test_shipping_is_free_at_exactly_3500`, `test_shipping_is_free_over_3500` |

## Results

`pytest -v` on `cart.py`: **25 passed, 3 failed**. The 3 failing tests found 2 defects.
I left those tests as they are, so the pipeline job fails on purpose.

## Defect 1: the stock check ignores what is already in the cart

- **Spec:** `add` raises `ValueError` "when the add would put more of a candy in the cart
  than its stock", and when a method raises an error the cart does not change.
- **What cart.py does:** line 24 compares only the new `quantity` with the stock
  (`if quantity > stock:`). It does not count the units already in the cart, so the
  cart can end up holding more than the stock.
- **How to see it:** Sour Worms has a stock of 5. Add 3, then add 3 more. The second add
  should raise `ValueError` and the cart should keep 3. Instead, no error is raised and
  the cart holds 6.
- **Failing tests and what pytest shows:**
  - `test_adding_past_the_stock_across_two_adds_raises_value_error`: `Failed: DID NOT RAISE ValueError`
  - `test_a_failed_add_over_the_stock_leaves_the_cart_unchanged`: `Failed: DID NOT RAISE ValueError`
- **Fix:** compare `self.items.get(name, 0) + quantity` with the stock.

## Defect 2: shipping is not free at exactly 3500

- **Spec:** "Shipping is free when the subtotal is 3500 or more, and 599 otherwise."
- **What cart.py does:** line 43 uses `if subtotal > FREE_SHIPPING_MINIMUM:` (greater
  than), so a subtotal of exactly 3500 still pays shipping.
- **How to see it:** 35 Lollipops at 100 = 3500 ($35.00). `total()` should return 3500,
  but it returns 4099 (3500 + 599).
- **Failing test and what pytest shows:**
  - `test_shipping_is_free_at_exactly_3500`: `assert 4099 == 3500`
- **Fix:** use `>=` instead of `>`.

## Rules that passed

All other rules match the specification. Adding and removing candy, `KeyError` and
`ValueError` for an unknown candy or a quantity below 1, `KeyError` coming first, `remove`
errors, the cart staying the same after those errors, `subtotal()`, the empty-cart total
of 0, and shipping under and over 3500 all work. The catalog is never changed.

## AI assistance

I used Claude as an assistant on this assignment,
It helped me plan and draft the tests and this report. I ran every test myself, checked each result, and committed and pushed the work myself. I can explain every test.
