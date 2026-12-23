# Twiggy Genie • local milestone 2
Use Python 3.12 in a virtual environment. From this directory run:

    python -m pip install -r requirements.txt
    python seed.py
    python test_accounts.py
    python test_app.py
    python -m uvicorn app:app --port 8000

Visit http://localhost:8000. Select preferences and click New profile to reset the session. Guests reset on refresh. Register with an address to save your profile, cart and orders locally in SQLite. Sign in again after closing your tab. Search and add items, review, confirm and track. Simulator steps every 15 seconds. No money changes hands.

POST /api/eval/token with JSON {"city":"Delhi","budget":500,"allergens":["peanut"],"diet":"veg"} and use token as Authorization: Bearer TOKEN on /mcp (Streamable HTTP). Optional lat and lng override city centroid. Approximate travel speed 20 km/h. Use exact allergen names in dataset README. Quantity sets count, zero removes. Previews expire after 300 seconds.

Local testing only. Guest state resets on restart. No production hosting, real LLM chat or official intent evaluation yet. Restaurant descriptions excluded. Before public use implement managed storage, login rate limits, structured tool models, verified user approval, full allergen normalization and external client tests.
