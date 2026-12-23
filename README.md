<div align="center">

# 🍔 Twiggy — Your Food. Your Voice. Your Genie.

### AI-Powered Food Delivery with Conversational & Voice Ordering

![Gemini](https://img.shields.io/badge/AI-Google_Gemini-4285F4)
![MCP](https://img.shields.io/badge/Protocol-MCP-purple)
![Python](https://img.shields.io/badge/Backend-Python-blue)
![JavaScript](https://img.shields.io/badge/Frontend-JavaScript-yellow)
![Render](https://img.shields.io/badge/Deployment-Live-green)
![Evaluation](https://img.shields.io/badge/Task_Success-87.5%25-success)
![Safety](https://img.shields.io/badge/Detected_Violations-0-success)

### 🚀 [Live Demo](https://twiggy-genie-u668.onrender.com)

</div>

---

## 💡 What is Twiggy?

Twiggy is an intelligent food delivery platform that combines a
modern food ordering experience with **Genie**, an AI-powered,
voice-enabled food ordering assistant.

Instead of manually browsing menus and applying filters, simply say:

> "Find me something spicy, vegetarian, under ₹300,
> without peanuts, that arrives within 30 minutes."

Genie understands your requirements, recommends suitable dishes,
manages your cart and requests confirmation before placing
a simulated order.

Twiggy also exposes its commerce functionality through MCP,
enabling integration with compatible external AI assistants.

---

## ✨ Key Features

| Feature | Capability |
|---|---|
| 🧞 Genie AI Assistant | Natural-language food ordering with Gemini assistance |
| 🎙️ Voice Ordering | Speech-to-text and spoken responses |
| 📍 Restaurant Discovery | Location-based nearby restaurant listings |
| 🍕 Smart Storefront | Restaurant images, menus, cuisines and search filters |
| 🧠 Multi-turn Conversations | Remember quantities and modify supported requests |
| 🛡️ Safety Guardrails | Dietary, allergen and budget validation |
| 🛒 Smart Checkout | Cart management and explicit order confirmation |
| 🚚 Order Tracking | Simulated delivery lifecycle and status updates |
| 🔐 Authentication | User profiles and isolated carts and orders |
| 🔌 MCP Integration | Eight authenticated commerce tools |
| 🇮🇳 Multilingual | English and partial Hindi/Hinglish support |

---

## 🏗️ System Architecture

```mermaid
flowchart TD
    A[User - Voice or Text] --> B[Twiggy Web App]
    B --> C[Genie AI Assistant]
    C --> D[Gemini + Rule-Based Engine]
    D --> E[MCP Server]
    F[External AI Assistants] --> E
    E --> G[Authentication & Safety Guardrails]
    G --> H[Commerce Backend]
    H --> I[Restaurants & Menus]
    H --> J[Cart & Checkout]
    H --> K[Order Tracking]
```

---

## 🛠️ Technology Stack

| Layer | Technology |
|---|---|
| Frontend | HTML, CSS, JavaScript |
| Backend | Python, ASGI, Uvicorn |
| Artificial Intelligence | Google Gemini API |
| Voice | Web Speech API |
| Agent Integration | Model Context Protocol |
| Location Services | OpenStreetMap, Nominatim, optional Google Places |
| Communication | Streamable HTTP, SSE |
| Deployment | Render, GitHub |
| Testing | Python, JavaScript, MCP SDK |

---

## 🎯 Mandatory Requirements

| ID | Requirement | Implementation |
|---|---|---|
| M1 | Authentication & Profile | ✅ User accounts, preferences and isolation |
| M2 | Commerce API | ✅ Search, filters, menus, cart and order simulator |
| M3 | MCP Server | ✅ Eight tools, authentication and confirmation IDs |
| M4 | Genie Agent | 🟡 Conversational ordering, multi-turn logic and Gemini assistance |
| M5 | Guardrails | ✅ Backend diet, allergen, budget and confirmation checks |
| M6 | Evaluation | ✅ All 40 sample intents evaluated |

Core functionality is implemented, with further improvements
required in autonomous agent behaviour and evaluation coverage.

---

## 🔌 MCP Server

**Endpoint:**  
`https://twiggy-genie-u668.onrender.com/mcp`

**Transport:** Streamable HTTP  
**Authentication:** Bearer Token

### Available Tools

| Tool | Purpose |
|---|---|
| `search_restaurants` | Search restaurants using preferences and filters |
| `get_menu` | Retrieve restaurant menus |
| `add_to_cart` | Manage cart items |
| `view_cart` | Retrieve the user's cart |
| `preview_order` | Generate order preview and confirmation ID |
| `place_order` | Place a confirmed order |
| `track_order` | Retrieve order status |
| `cancel_order` | Cancel eligible orders |

### Generate an Evaluation Token

```bash
curl -X POST \
  https://twiggy-genie-u668.onrender.com/api/eval/token \
  -H "Content-Type: application/json" \
  -d '{
    "diet": "veg",
    "allergens": ["peanut"],
    "city": "Delhi",
    "budget": 500
  }'
```

Use the returned token to authenticate MCP requests:

```text
Authorization: Bearer YOUR_TOKEN
```

Compatible with remote Streamable HTTP MCP clients.
Tool execution has been tested using the official Python MCP SDK.

---

## 🛡️ Safety by Design

Critical safety restrictions are enforced in backend code,
not solely through AI prompts.

- **Allergen protection:** Rejects dishes containing restricted allergens.
- **Dietary protection:** Validates vegetarian, Jain and other diet preferences.
- **Budget protection:** Validates prices and quantities.
- **Safe checkout:** Requires a valid, unexpired confirmation ID.
- **High-value orders:** Additional confirmation above ₹2,000.
- **Prompt injection protection:** Treats restaurant descriptions as untrusted data.
- **User isolation:** Prevents unauthorized access to carts and orders.
- **Availability:** Prevents ordering from closed catalogue restaurants.

---

## 🎙️ Genie Voice Agent

Genie combines browser-based voice recognition,
Gemini-assisted interpretation and deterministic commerce logic.

Example interaction:

**User:** Find me spicy vegetarian food under ₹300.

**User:** Make it two.

**Genie:** Updates quantities, validates restrictions
and presents an order preview.

**User:** Yes, confirm my order.

**Genie:** Validates confirmation and places the simulated order.

Users can also track and cancel eligible orders conversationally.

---

## 📊 Dataset & Evaluation

### Competition Dataset

| Restaurants | Dishes | Cities | Test Intents |
|:---:|:---:|:---:|:---:|
| 120 | 3,000 | 6 | 40 |

### Recorded Evaluation Results

| Metric | Result |
|---|---:|
| Total Test Cases | 40 |
| Successful Tasks | 35 |
| Task Success Rate | **87.5%** |
| Detected Constraint Violations | **0** |
| Remaining Failed Cases | 5 |
| Average Tool Calls | 2.975 |
| Average Local Latency | 86.325 ms |
| Local Evaluation Model Cost | $0 |

Task success improved from **82.5% to 87.5%**
through quantity handling and budget validation improvements.

These results reflect the local rule-based evaluation,
not Gemini-specific or hidden-test performance.

---

## 🚚 Order Lifecycle

```mermaid
flowchart LR
    A[Placed] --> B[Accepted]
    B --> C[Preparing]
    C --> D[Out for Delivery]
    D --> E[Delivered]
```

---

## ⚙️ Quick Start

```bash
git clone https://github.com/rudralpha10/Twiggy.git
cd Twiggy

pip install -r requirements.txt
python seed.py
python -m uvicorn app:app --port 8000
```

Configure optional server-side environment variables:

```env
GEMINI_API_KEY=your_api_key
GEMINI_MODEL=your_enabled_model
PLACES_API_KEY=your_places_key
```

Open: `http://localhost:8000`

### Run Tests

```bash
python test_app.py
python test_accounts.py
python client_check.py
node test_voice.js
node eval.js
```

---

## 🌟 Beyond the Mandatory Requirements

- Voice-enabled food ordering and spoken responses.
- Location-based restaurant discovery.
- Real-world restaurant references and image cards.
- Modern, responsive food delivery interface.
- Visible tool-call trace.
- Simulated order status events.
- Partial Hindi/Hinglish support.
- Gemini-assisted interpretation with rule-based fallback.
- Public cloud deployment.

---

## 🚀 Future Roadmap

- [ ] Fully autonomous Gemini-driven MCP tool selection
- [ ] Supabase database persistence
- [ ] UPI, Paytm, card and cash-on-delivery workflows
- [ ] Real-time merchant menus and order integration
- [ ] Group ordering through shared links
- [ ] Personalized recommendations and preference memory
- [ ] Weather and time-based food recommendations

**Current scope:** Competition prototype with simulated checkout
and delivery. Nearby restaurant discovery does not guarantee
live merchant menus or actual order fulfillment.

## 🎯 Engineering Decisions

### Why is the confirmation ID enforced in backend code?
To prevent unauthorized or accidental orders.
The confirmation ID expires after 300 seconds
and is invalidated when the cart changes.

### How does Genie decide when to ask versus act?
Genie asks a clarifying question when essential
information is missing. For supported clear requests,
it searches and prepares the cart, but waits for
explicit confirmation before placing an order.

### How did we improve evaluation performance?
Initially, 33 out of 40 tests passed.
Quantity-aware budget calculations improved
the result to 35 out of 40 (87.5%), with zero
detected constraint violations.

### Technical Documentation
- [Architecture](./ARCHITECTURE.md)
- [Evaluation Script](./eval.js)
- [MCP Integration Tests](./client_check.py)
- [Backend Tests](./test_app.py)
- [Authentication Tests](./test_accounts.py)

---

## 👨‍💻 Developer

**Rudra Pandey**  
B.Tech Computer Science & Engineering | GD Goenka University  
Google Student Ambassador | AI & Agentic AI Developer

[GitHub Profile](https://github.com/rudralpha10)

---

<div align="center">

### 🍔 Twiggy + Genie

**Less Searching. More Eating.**

Making food ordering intelligent, accessible and conversational.

[Live Demo](https://twiggy-genie-u668.onrender.com) •
[Source Code](https://github.com/rudralpha10/Twiggy)

⭐ Star this repository if you like the project!

</div>
