Create venv `python -m venv .venv`

Running with venv
- Ubuntu: `$ source .venv/bin/activate`
- Windows: `.venv\Scripts\Activate.ps1`

Output requirement with `pip freeze > requirements.txt`

Install requirement with `pip install -r requirements.txt`

Run fastapi with `fastapi dev main.py`