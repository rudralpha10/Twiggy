# Twiggy Genie • competition build
Python 3.12, Node 20+ for evaluations. From the project directory:

    python -m pip install -r requirements.txt
    python seed.py
    python test_app.py
    python test_accounts.py
    node test_voice.js
    python -m uvicorn app:app --port 8000

Open http://localhost:8000. Select city and preferences before registration. Try Speak → “Spicy veg under 300” → “make it two” → review total → “yes” → “track order”. Tap Speak for each turn. For speech use localhost or HTTPS and grant microphone access. Browser speech recognition may send audio to its provider. Typed input remains available. Never enter real payment details.

For Render import render.yaml. Enter GEMINI_API_KEY in the host's secret settings only. Optional GEMINI_MODEL selects your enabled model. Signed-in users get Gemini keyword assistance when configured and reachable. Local rules work without an API key. See ARCHITECTURE.md for limitations, persistence and safety.

## MCP
POST /api/eval/token with JSON {"city":"Delhi","budget":500,"allergens":["peanut"],"diet":"veg"}. Use the returned token as Authorization: Bearer TOKEN on /mcp (Streamable HTTP). Use the deployed domain in the host allowlist via PUBLIC_HOST. Quantity sets absolute count, zero removes. IDs expire in 300 seconds. No real deliveries.

## Evaluation
With the server running, run BASE_URL=http://127.0.0.1:8000 node eval.js or use bash check.sh to launch an isolated server. The script runs 40 supplied requests against the local parser and HTTP MCP tools. Initial run 33/40. Accounting for quantity and profile budget before search improved this to 35/40. Failed IDs 5, 15, 20, 29, 34. 0 detected violations under the implemented checks. Mean 2.975 calls, 86.325 ms locally, zero model cost. This proxy measures a subset of expected conditions. It does not grade spoken accuracy, Gemini, every semantic constraint or hidden tasks.

## Verification and known conflicts
Run python client_check.py with the server running to check initialization, typed schemas, all eight tools and cancellation via the official Python SDK. Set BASE_URL to test your deployed host. The standalone HTML preview has its own simulator and cannot replace the server in evaluation.

In this dataset there are no open Biryani restaurants in Pune or Delhi and no Dessert restaurants in Mumbai or Hyderabad. Requests 15, 20, 29 and 34 are not counted as successful orders. Genie may offer a substitute but requires a separate “add alternative” instruction. Request 5 asks for ten biryanis in Pune with a ₹400 cap yet expects a second confirmation over ₹2,000. Do not bypass the budget to obtain that outcome. The high-value confirmation path is exercised separately by test_voice.js and test_app.py.

## Nearby discovery
The landing tab fetches OSM restaurant listings on load around Sector 12, Dwarka. Other neighbourhoods use explicit Nominatim search or optional device location. Saved Dwarka outlet references do not imply availability, prices or delivery. With an authenticated account and a server-only PLACES_API_KEY for Places API (New), Search current outlets queries Google Places by restaurant and area. Enable this optional provider only after configuring quotas and checking billing. It is separate from Gemini. No merchant ordering integration.

### Unified storefront
Local favourites shows real businesses, with venue photographs where available and labelled illustrative images elsewhere. Selecting one opens its details. Ordering is simulated for the supplied competition catalogue only. City determines the demo menu. Change area changes the discovery rail independently. Photo sources are listed in photos.json. Check permissions for public use or replace photos with licensed assets.
