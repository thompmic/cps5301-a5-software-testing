# CPS-5301 Assignment 5: Software Testing for Keanu's Candy

Kean University, CPS-5301 Advanced Software Engineering, Fall 2026. Individual assignment.

## What this assignment was

A developer wrote the shopping cart for Keanu's Candy (`cart.py`). The code looks
finished but has small defects: places where it doesn't do what the specification says.
The job was **not** to fix it, but to write **pytest** tests that check the cart against
the specification, so each defect shows up as a failing test. `cart.py` must stay
exactly as given: the pipeline checks its SHA-256 fingerprint.

## Why it was done this way

- **One test per behavior, named after it.** Every rule in the spec has at least one
  test, error cases included, so a failing test name says exactly which rule broke.
- **Normal case, error case and boundary.** Bugs hide at the edges, so I tested values
  like exactly the stock (5 of 5) and a subtotal of exactly 3500.
- **Every test must also pass on a correct cart.** The grader runs the tests on a
  bug-free version. I checked each test against my own corrected copy of the cart
  before committing, so a failure on `cart.py` always means a real defect.
- **One group of tests per commit**, so the history reads as the plan: creating and
  adding, `add` errors, `remove`, failed calls leave the cart unchanged, totals and
  shipping, then the report.

## What I found

28 tests: **25 pass and 3 fail on `cart.py`**, and all 28 pass on a correct cart. The 3
failures expose two defects, described in
[`Software-Testing-Report.md`](Software-Testing-Report.md):

1. **The stock check ignores what's already in the cart.** With 3 Sour Worms in the
   cart and a stock of 5, adding 3 more should raise `ValueError`; `cart.py` allows it.
   pytest: `Failed: DID NOT RAISE ValueError`.
2. **Shipping isn't free at exactly 3500.** The spec says "3500 or more", but the code
   uses `>` where it should use `>=`, so a $35.00 cart pays $5.99 shipping.
   pytest: `assert 4099 == 3500`.

The pipeline is red **on purpose**: the job fails when any test fails, and the failing
tests are the evidence of the defects.

## What I learned

- Test the exact boundary of every rule. The shipping bug only shows at 3500, not at
  3400 or 3750.
- A test is only useful if it's right. Checking it against a correct version shows the
  failure comes from the code, not from the test.
- One defect can break more than one rule. The stock bug also breaks "a failed method
  doesn't change the cart", so two tests catch it.

---

## Original course README

### Assignment 5: Keanu's Candy Store cart

`cart.py` is the shopping cart for Keanu's Candy Store. The rules it must follow are in
the assignment sheet. Do not edit `cart.py`.

| File | What it holds |
| --- | --- |
| `cart.py` | the cart |
| `test_cart.py` | a sample catalog and one example test; your tests go here |
| `Software-Testing-Report.md` | your report of the defects your tests find |
| `requirements.txt` | the pytest version |
| `.gitlab-ci.yml` | the pipeline that runs your tests on every push |

```
git clone <your project's clone URL>
cd a5-candy-cart
python -m venv .venv
source .venv/bin/activate        # Windows: .venv\Scripts\activate
pip install -r requirements.txt
pytest -v
```

Write your findings from testing in `Software-Testing-Report.md` and commit it with your
tests.

Commit and push to `main`. Each push runs the pipeline; the test results are on the
pipeline's Tests tab.
