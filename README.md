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
With the server running, run BASE_URL=http://127.0.0.1:8000 node eval.js or use bash check.sh to launch an isolated server. The script runs 40 supplied requests against the local parser and HTTP MCP tools. Initial run 33/40. Accounting for quantity and profile budget before search improved this to 35/40. Failed IDs 5, 15, 20, 29, 34. 0 detected violations under the implemented checks. Mean 2.825 calls, 22.65 ms locally, zero model cost. This proxy measures a subset of expected conditions. It does not grade spoken accuracy, Gemini, every semantic constraint or hidden tasks.
