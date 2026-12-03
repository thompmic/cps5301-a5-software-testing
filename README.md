# Assignment 5: Keanu's Candy Store cart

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
