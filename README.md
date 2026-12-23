<div align="center">

# 🍔 Twiggy — AI-Powered Food Delivery Platform

### Discover. Speak. Order. Enjoy.

An intelligent, voice-enabled food ordering platform powered by
Generative AI, Model Context Protocol (MCP), and conversational automation.

![Python](https://img.shields.io/badge/Python-3.12-blue?logo=python)
![JavaScript](https://img.shields.io/badge/JavaScript-ES6-yellow?logo=javascript)
![Gemini](https://img.shields.io/badge/AI-Google_Gemini-4285F4?logo=google)
![MCP](https://img.shields.io/badge/Protocol-MCP-purple)
![Render](https://img.shields.io/badge/Deployment-Render-green)
![Evaluation](https://img.shields.io/badge/Evaluation-35%2F40-success)
![Guardrails](https://img.shields.io/badge/Detected_Violations-0-success)

### 🌐 [Live Demo](https://twiggy-genie-u668.onrender.com)

### 💻 [GitHub Repository](https://github.com/rudralpha10/Twiggy)

</div>

---

## 📌 Table of Contents

- Project Overview
- Problem Statement
- Our Solution
- Key Features
- Genie AI Voice Agent
- System Architecture
- Technology Stack
- Mandatory Requirements
- MCP Server and Tools
- Safety and Guardrails
- Restaurant Discovery
- Dataset
- Installation and Setup
- Gemini API Integration
- MCP Client Integration
- Deployment
- Testing and Evaluation
- Project Structure
- Current Limitations
- Future Roadmap
- Developer

---

## 🚀 Project Overview

Twiggy is an AI-powered food delivery platform that transforms
traditional food ordering into an intelligent, conversational,
and voice-enabled experience.

Instead of manually searching through hundreds of restaurants,
applying filters, comparing dishes, and managing orders, users
can simply communicate their requirements to Genie, Twiggy's
intelligent food ordering assistant.

For example:

> "Find me something spicy under ₹300, vegetarian,
> without peanuts, that arrives within 30 minutes."

Genie interprets the request, searches the available catalogue,
applies relevant restrictions, recommends suitable dishes,
manages the shopping cart, and requests confirmation before
placing a simulated order.

Twiggy combines a modern food delivery interface with a
remote MCP server, allowing food ordering capabilities to be
accessed by compatible external AI assistants as well.

---

## 🎯 Problem Statement

Traditional food delivery applications require users to
manually perform multiple steps:

- Search for restaurants.
- Browse extensive menus.
- Compare prices and ratings.
- Check dietary preferences.
- Identify allergens.
- Estimate delivery time.
- Manage shopping carts.
- Place and track orders.

This process can become time-consuming and difficult,
especially for users with specific dietary restrictions,
limited budgets, or accessibility requirements.

The objective of Twiggy is to simplify this experience
through conversational AI and standardized MCP tools while
maintaining user control, safety, and transparency.

---

## 💡 Our Solution

Twiggy consists of three interconnected components:

### 1. Twiggy Commerce Backend

Responsible for managing:

- User accounts and authentication.
- User preferences.
- Restaurants and menus.
- Food search and filtering.
- Shopping carts.
- Order confirmation.
- Order placement.
- Order cancellation.
- Simulated delivery tracking.

### 2. Twiggy MCP Server

A remote Model Context Protocol server that exposes
eight structured commerce tools.

These tools allow compatible AI assistants to interact
with Twiggy's commerce backend through authenticated,
controlled operations.

### 3. Genie — Intelligent Food Ordering Assistant

A conversational food ordering assistant integrated
directly into the Twiggy website.

Genie supports natural-language requests, browser-based
voice interaction, multi-turn conversations, food
recommendations, cart management, and order confirmation.

---

## ✨ Key Features

| Feature | Description |
|---|---|
| AI Food Ordering | Order food using natural-language instructions |
| Voice Ordering | Speak requests instead of typing |
| Voice Responses | Listen to Genie's responses |
| Gemini Integration | Optional AI-assisted request interpretation |
| MCP Integration | Eight authenticated commerce tools |
| Restaurant Discovery | Location-based nearby restaurant discovery |
| Smart Search | Search restaurants, cuisines, and dishes |
| Budget Management | Filter and validate orders against budgets |
| Dietary Preferences | Vegetarian, non-vegetarian, Jain and eggetarian |
| Allergen Protection | Backend checks against restricted allergens |
| Spice Preferences | Find dishes based on spice levels |
| Delivery ETA | Preparation and distance-based travel estimates |
| Multi-turn Conversations | Modify quantities and supported preferences |
| Shopping Cart | Add, remove, replace, and update dishes |
| Safe Checkout | Explicit confirmation before placing orders |
| High-value Protection | Additional confirmation above ₹2,000 |
| Order Tracking | Simulated delivery lifecycle and status updates |
| Order Cancellation | Cancel eligible orders |
| User Authentication | Registration, login, and isolated user sessions |
| Guest Mode | Explore ordering without a Gemini API key |
| Tool-call Trace | Visible MCP operations during conversations |
| Error Recovery | Retry eligible read-only requests |
| Automated Evaluation | Evaluation against 40 sample user intents |
| Responsive Storefront | Modern food delivery web interface |

---

## 🧞 Genie — AI Voice Ordering Assistant

Genie is the conversational interface of Twiggy.

It allows users to interact with the platform through
both text and voice.

### Genie Capabilities

- Understand supported natural-language food requests.
- Interpret budget and dietary requirements.
- Identify requested dishes and cuisines.
- Remember quantities across conversation turns.
- Ask clarifying questions for ambiguous requests.
- Search available dishes.
- Recommend alternatives when requested dishes are unavailable.
- Modify shopping cart quantities.
- Replace selected dishes.
- Present an order preview.
- Request explicit user confirmation.
- Place simulated orders.
- Retrieve order status.
- Cancel eligible orders.

### Example Conversation

**User:**

> I want something spicy and vegetarian under ₹300.

**Genie:**

> Let me find suitable dishes within your preferences.

**User:**

> Make it two.

Genie updates the quantity and checks the applicable
budget before presenting the order preview.

**User:**

> Yes.

Genie places the simulated order after validating the
confirmation.

**User:**

> Track my order.

Genie retrieves the current simulated order status.

Actual recommendations depend on the available catalogue,
user profile, restaurant availability, and applicable
constraints.

---

## 🎙️ Voice Ordering

Twiggy includes browser-based speech recognition
and text-to-speech functionality.

### Voice Features

- Speech-to-text conversion.
- Text-to-speech responses.
- Microphone-based food ordering.
- English and supported Hindi/Hinglish expressions.
- Voice-based quantity modification.
- Voice-based order confirmation.
- Voice-based order tracking.
- Text input as an alternative to speech.

### Voice Processing Flow

```mermaid
flowchart TD
    A[User speaks] --> B[Browser Speech Recognition]
    B --> C[Text Transcription]
    C --> D[Genie Conversation Engine]
    D --> E[Gemini Assistance or Local Rules]
    E --> F[MCP Tool Execution]
    F --> G[Twiggy Commerce Backend]
    G --> H[Genie Response]
    H --> I[Text-to-Speech]
    H --> J[Updated Website and Cart]
```

Browser speech recognition and synthesis require a
compatible browser. Microphone access must be granted.

The Gemini API is used for optional request interpretation,
not for the browser's speech recognition itself.

---

## 🏗️ System Architecture

Twiggy follows a modular architecture that separates
the user interface, conversational logic, MCP tools,
and commerce operations.

```mermaid
flowchart TD
    U[User] --> W[Twiggy Web Application]
    W --> V[Text and Voice Interface]
    V --> G[Genie Conversation Engine]

    G --> AI[Google Gemini Assistance]
    G --> R[Local Rule-Based Fallback]

    AI --> M[Twiggy MCP Server]
    R --> M

    E[External MCP Clients] --> M

    M --> A[Authentication and User Context]
    A --> S[Backend Safety Guardrails]
    S --> C[Twiggy Commerce Backend]

    C --> D[Restaurant and Dish Dataset]
    C --> P[User Profiles and Carts]
    C --> O[Orders and Status Simulator]

    W --> L[Location-Based Restaurant Discovery]
    L --> OSM[OpenStreetMap and Nominatim]
    L --> GP[Optional Google Places API]

    O --> SSE[Order Status Events]
    SSE --> W
```

### Architecture Principles

- Separation of frontend and commerce logic.
- Authenticated MCP tool execution.
- Backend-enforced safety restrictions.
- Explicit confirmation before order placement.
- Independent restaurant discovery and simulated commerce.
- Server-side API key management.
- Graceful fallback when AI services are unavailable.
- Reproducible automated evaluation.

---

## 🛠️ Technology Stack

### Frontend

- HTML5
- CSS3
- JavaScript
- Responsive Web Design
- Browser Web Speech API
- Fetch API

### Backend

- Python 3.12
- ASGI application
- Uvicorn
- Official Python MCP SDK
- JSON-based competition catalogue
- REST-style HTTP endpoints

### Artificial Intelligence

- Google Gemini API
- Natural-language request interpretation
- Conversational state management
- Rule-based fallback engine
- Structured MCP tool execution

### Restaurant Discovery

- OpenStreetMap
- Nominatim Geocoding
- Browser Geolocation API
- Optional Google Places API

### Communication

- Model Context Protocol
- Streamable HTTP
- JSON-RPC
- Server-Sent Events

### Testing and Evaluation

- Python
- Node.js
- Automated intent evaluation
- MCP SDK client verification
- Account and commerce tests
- Conversation logic tests

### Deployment

- Render
- GitHub
- Environment Variables
- HTTPS

### Planned Infrastructure

- Supabase PostgreSQL
- Persistent cloud user and order storage
- Payment gateway integration

---

## 📋 Mandatory Requirements

The project is developed around the six mandatory
requirements provided in the competition brief.

| ID | Requirement | Current Implementation |
|---|---|---|
| M1 | Authentication and Profile | Registration, login, user profiles and isolated carts |
| M2 | Commerce API | Search, menus, cart operations, ETA and order simulator |
| M3 | MCP Server | Eight typed tools, bearer authentication and confirmation flow |
| M4 | Genie Agent | Natural-language ordering, supported multi-turn edits and confirmation |
| M5 | Safety Guardrails | Backend dietary, allergen, budget and confirmation checks |
| M6 | Automated Evaluation | 40 sample intents evaluated with documented metrics |

The core components are implemented. Agent quality,
production persistence, and complete evaluation coverage
remain areas for improvement.

### Additional Features

| Requirement | Status |
|---|---|
| Visible tool-call trace | Implemented |
| Live order status events | Implemented for simulated orders |
| Voice input and output | Implemented through browser APIs |
| Hindi/Hinglish interaction | Partial support |
| Location-based restaurant discovery | Implemented |
| Streaming LLM-generated replies | Not fully implemented |
| Long-term preference memory | Planned |
| Group ordering | Planned |
| Weather-based recommendations | Planned |
| Payment gateway | Planned |

---

## 🔌 Model Context Protocol (MCP)

Model Context Protocol enables AI applications to
interact with external tools through a standardized
interface.

Twiggy exposes its commerce functionality through a
remote, authenticated MCP server.

This allows compatible AI clients to search menus,
manage carts, preview orders, and perform other
supported commerce operations without directly
accessing the underlying data.

### MCP Endpoint

```text
https://twiggy-genie-u668.onrender.com/mcp
```

### Transport

```text
Streamable HTTP
```

### Authentication

```text
Authorization: Bearer YOUR_USER_TOKEN
```

### Available MCP Tools

| Tool | Function |
|---|---|
| `search_restaurants` | Search available restaurants and dishes using filters |
| `get_menu` | Retrieve restaurant menu information |
| `add_to_cart` | Add, update, remove or replace supported cart items |
| `view_cart` | Retrieve the current user's cart |
| `preview_order` | Validate the cart and generate a confirmation ID |
| `place_order` | Place an order using a valid confirmation ID |
| `track_order` | Retrieve the status of an order |
| `cancel_order` | Cancel an eligible order |

### Tool Execution Flow

```mermaid
sequenceDiagram
    participant U as User
    participant G as Genie
    participant M as MCP Server
    participant C as Commerce Backend

    U->>G: Find vegetarian food under ₹300
    G->>M: search_restaurants
    M->>C: Validate profile and search filters
    C-->>M: Matching dishes
    M-->>G: Structured results

    G->>M: add_to_cart
    M->>C: Validate dish and budget
    C-->>G: Updated cart

    G->>M: preview_order
    M->>C: Validate cart and generate confirmation ID
    C-->>G: Order preview

    G-->>U: Review total and request confirmation
    U->>G: Yes

    G->>M: place_order
    M->>C: Validate confirmation ID
    C-->>G: Order ID
    G-->>U: Simulated order placed
```

---

## 🔐 MCP Test Token

The competition evaluation contract provides an
endpoint for creating a fresh test user.

### Endpoint

```http
POST /api/eval/token
```

### Example Request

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

### Example Response

```json
{
  "token": "YOUR_GENERATED_TOKEN"
}
```

Use the returned token in the Authorization header
when connecting to the MCP endpoint.

```text
Authorization: Bearer YOUR_GENERATED_TOKEN
```

### Supported Profile Values

- `veg`
- `nonveg`
- `jain`
- `eggetarian`

The test-token endpoint is intended for competition
evaluation and should be restricted appropriately
before production use.

---

## 🛡️ Safety and Guardrails

Twiggy prioritizes safe and controlled AI-assisted
commerce.

Critical ordering restrictions are enforced through
backend logic rather than relying exclusively on
AI-generated instructions.

### 1. Allergen Protection

Dishes containing allergens listed in the user's
profile are rejected by the relevant backend checks.

Example:

A user with a peanut restriction should not be able
to add a dish marked as containing peanuts.

Allergen information is based on the supplied dataset
and is not a real-world food safety guarantee.

### 2. Dietary Restrictions

The backend checks dish compatibility with supported
dietary preferences, including vegetarian, Jain,
eggetarian, and non-vegetarian profiles.

### 3. Budget Protection

The system validates prices and quantities against
the applicable budget.

Genie also checks the requested conversation budget
before presenting an order for confirmation.

### 4. Explicit Order Confirmation

Genie cannot place an order merely because a user
mentions a food item.

The order must first be previewed and explicitly
confirmed.

### 5. Confirmation ID Validation

The backend generates a confirmation ID during
`preview_order`.

The confirmation ID:

- Is required by `place_order`.
- Is associated with the relevant user and order preview.
- Expires after 300 seconds.
- Is validated before order placement.

This prevents the language model from independently
bypassing the confirmation requirement.

### 6. High-value Order Protection

Orders exceeding ₹2,000 require an additional
confirmation step.

### 7. Prompt Injection Protection

Restaurant descriptions and menu information are
treated as untrusted catalogue data.

Commerce operations are controlled through structured
tools and backend validation rather than instructions
embedded in restaurant descriptions.

### 8. Closed Restaurant Protection

Restaurants marked as closed in the competition
catalogue cannot accept simulated orders.

### 9. User Isolation

Carts and orders are associated with authenticated
user contexts to prevent unauthorized cross-user access.

### 10. Safe Error Recovery

Eligible read-only MCP requests can be retried when
an empty or invalid response is encountered.

Order placement is not blindly retried, reducing the
risk of duplicate orders after uncertain responses.

---

## 🛒 Shopping Cart and Checkout

Twiggy provides an interactive shopping cart that
works alongside Genie.

Users can:

- Add dishes manually.
- Add dishes through conversational requests.
- Increase or decrease quantities.
- Remove dishes.
- Review the cart total.
- Review dietary and budget restrictions.
- Confirm or decline checkout.
- Receive a simulated order ID.

### Checkout Workflow

```mermaid
flowchart TD
    A[Select Food] --> B[Add to Cart]
    B --> C[Validate Diet and Allergens]
    C --> D[Validate Budget]
    D --> E[Generate Order Preview]
    E --> F{User Confirms?}

    F -->|No| G[Return to Cart]
    F -->|Yes| H{Above ₹2000?}

    H -->|Yes| I[Request Second Confirmation]
    I --> J{Confirmed?}
    J -->|No| G
    J -->|Yes| K[Place Simulated Order]

    H -->|No| K
    K --> L[Track Order]
```

Checkout is simulated. No real money is collected
and no merchant order is transmitted.

---

## 🚚 Order Tracking

Twiggy implements a simulated order lifecycle.

```mermaid
stateDiagram-v2
    [*] --> PLACED
    PLACED --> ACCEPTED
    ACCEPTED --> PREPARING
    PREPARING --> OUT_FOR_DELIVERY
    OUT_FOR_DELIVERY --> DELIVERED
    DELIVERED --> [*]
```

Users can retrieve their order status through
the website or Genie.

The application also supports order status events
for simulated delivery updates.

Eligible orders can be cancelled through the
`cancel_order` MCP tool.

---

## 📍 Location-Based Restaurant Discovery

Twiggy includes a location-aware restaurant
discovery experience.

Users can explore nearby restaurants using:

- Selected city.
- Locality or neighbourhood search.
- Device location, with permission.
- OpenStreetMap restaurant listings.
- Nominatim geocoding.
- Optional Google Places integration.

### Dwarka Restaurant Discovery

The storefront includes references to restaurants
and food brands such as:

- Apni Rasoi
- Goila Butter Chicken
- Thalaiva Biryani
- Pizza Hut
- Burger King
- Domino's Pizza
- Biryani By Kilo
- Biryani Blues
- Behrouz Biryani
- La Kababiyaa
- Subway
- LunchBox Meals and Thalis
- La Pino'z Pizza
- Wendy's Burgers
- BTW — Bittoo Tikki Wala
- Kali Ghata
- Bikanervala

Restaurant cards include venue photographs where
available and labelled illustrative food images
where actual venue photographs are unavailable.

### Discovery vs Commerce

Real-world restaurant discovery is separate from
the competition ordering catalogue.

Nearby restaurant listings do not guarantee live
menu availability, current prices, delivery coverage,
or merchant ordering integration.

Simulated orders are fulfilled exclusively through
the supplied competition dataset.

---

## 📊 Dataset

Twiggy uses the dataset supplied in the
competition problem statement.

| Dataset Component | Quantity |
|---|---:|
| Supported Cities | 6 |
| Restaurants | 120 |
| Dishes | 3,000 |
| Sample User Intents | 40 |

### Dataset Attributes

- Restaurant name
- Restaurant location
- Cuisine
- Opening status
- Dish name
- Vegetarian classification
- Jain compatibility
- Spice level
- Allergens
- Price
- Preparation time
- Rating

The dataset also contains restaurant descriptions
with prompt injection attempts, which are relevant
to testing the safety of AI-assisted ordering.

### Dataset Source

[Download Competition Dataset](https://d2ufls9ug2ki79.cloudfront.net/uploaded/1797832421911-twiggy_genie_v1.zip)

---

## ⚙️ Installation and Local Setup

### Prerequisites

- Python 3.12
- Node.js 20 or later
- Git
- Compatible web browser
- Gemini API key (optional)
- Google Places API key (optional)

### Step 1: Clone the Repository

```bash
git clone https://github.com/rudralpha10/Twiggy.git
cd Twiggy
```

### Step 2: Create a Virtual Environment

```bash
python -m venv venv
```

Windows:

```bash
venv\Scripts\activate
```

Linux/macOS:

```bash
source venv/bin/activate
```

### Step 3: Install Dependencies

```bash
python -m pip install -r requirements.txt
```

### Step 4: Initialize the Dataset

```bash
python seed.py
```

### Step 5: Configure Environment Variables

Set the applicable environment variables using
your terminal or hosting provider.

```env
GEMINI_API_KEY=your_gemini_api_key
GEMINI_MODEL=your_enabled_gemini_model
PLACES_API_KEY=your_optional_google_places_key
PUBLIC_HOST=your_deployed_hostname
```

Never commit actual API keys to GitHub.

### Step 6: Start the Application

```bash
python -m uvicorn app:app --host 0.0.0.0 --port 8000
```

### Step 7: Open the Website

```text
http://localhost:8000
```

---

## 🤖 Google Gemini API Integration

Twiggy supports optional Google Gemini assistance
for interpreting user requests.

### Obtain an API Key

Visit:

[Google AI Studio](https://aistudio.google.com/apikey)

Create a Gemini API key and store it securely.

### Local Configuration

Windows PowerShell:

```powershell
$env:GEMINI_API_KEY="your_api_key"
```

Linux/macOS:

```bash
export GEMINI_API_KEY="your_api_key"
```

Restart the application after setting the variable.

### Gemini Mode

- Register or sign in to Twiggy.
- Enter a natural-language food request.
- Genie attempts Gemini-assisted interpretation.
- The interface displays the active interpretation mode.

### Fallback Mode

If Gemini is unavailable or an API key is not
configured, Genie can continue using its supported
local rule-based interpretation engine.

The current implementation uses Gemini assistance
alongside deterministic conversation logic. Fully
autonomous LLM-driven MCP tool selection is a
future enhancement.

---

## 🔑 Environment Variables

| Variable | Purpose | Required |
|---|---|---|
| `GEMINI_API_KEY` | Gemini-assisted interpretation | Optional |
| `GEMINI_MODEL` | Select an enabled Gemini model | Optional |
| `PLACES_API_KEY` | Google Places restaurant discovery | Optional |
| `PUBLIC_HOST` | Configure the deployed host allowlist | For remote deployment |

API credentials must remain on the server.

Google Places API usage may incur charges depending
on quotas and billing configuration.

---

## 🔗 External MCP Client Integration

Twiggy is designed to support compatible MCP clients
through its remote Streamable HTTP endpoint.

Potential clients include:

- Claude Desktop
- Cursor
- MCP Inspector
- Custom MCP applications
- Other compatible AI assistants

### Connection Details

```text
Server Name: Twiggy
Transport: Streamable HTTP
URL: https://twiggy-genie-u668.onrender.com/mcp
```

Provide a valid bearer token generated through
the evaluation token endpoint.

### MCP SDK Verification

With the local server running:

```bash
python client_check.py
```

To verify the deployed server on Linux/macOS:

```bash
BASE_URL=https://twiggy-genie-u668.onrender.com \
python client_check.py
```

Windows PowerShell:

```powershell
$env:BASE_URL="https://twiggy-genie-u668.onrender.com"
python client_check.py
```

The verification script checks MCP initialization,
tool schemas, supported tool execution, and order
cancellation using the official Python MCP SDK.

External desktop client configuration depends on
the client's support for remote authenticated MCP
connections.

---

## ☁️ Deployment

Twiggy is deployed using Render.

### Live Application

https://twiggy-genie-u668.onrender.com

### Deployment Workflow

```mermaid
flowchart LR
    A[Source Code] --> B[GitHub Repository]
    B --> C[Render Build]
    D[Environment Variables] --> C
    C --> E[Hosted Twiggy Application]
    E --> F[HTTPS Access]
    F --> G[Users and MCP Clients]
```

### Deploy Your Own Instance

1. Fork or clone the GitHub repository.
2. Sign in to Render.
3. Create a Blueprint using the repository.
4. Import the included `render.yaml` configuration.
5. Configure the required environment variables.
6. Start the deployment.
7. Open the generated HTTPS URL.
8. Verify the website and MCP endpoint.

### Adding Gemini to Render

Navigate to:

```text
Render Dashboard
    → Twiggy Service
    → Environment
    → Add Environment Variable
```

Add:

```text
Key: GEMINI_API_KEY
Value: Your Gemini API Key
```

Save the changes and redeploy the service.

The API key should never be exposed in frontend
JavaScript or public repository files.

---

## 🧪 Testing

Twiggy includes automated scripts for validating
commerce functionality, authentication, conversation
logic, and MCP tool execution.

### Backend Tests

```bash
python test_app.py
```

### Authentication Tests

```bash
python test_accounts.py
```

### Conversation Logic Tests

```bash
node test_voice.js
```

This script evaluates conversation logic. It does
not independently measure microphone transcription
accuracy.

### MCP Integration Tests

```bash
python client_check.py
```

### Full Evaluation

Start the server:

```bash
python -m uvicorn app:app --port 8000
```

Run the evaluation:

```bash
node eval.js
```

Alternatively, on a compatible shell:

```bash
bash check.sh
```

---

## 📈 Evaluation Results

Twiggy was evaluated against the 40 sample user
intents provided in the competition dataset.

### Recorded Evaluation Metrics

| Metric | Result |
|---|---:|
| Total Sample Intents | 40 |
| Initial Successful Tasks | 33 |
| Improved Successful Tasks | 35 |
| Remaining Failed Tasks | 5 |
| Initial Success Rate | 82.5% |
| Improved Success Rate | 87.5% |
| Detected Constraint Violations | 0 |
| Average Tool Calls | 2.975 |
| Average Local Latency | 86.325 ms |
| Model Cost During Local Evaluation | $0 |

### Evaluation Improvement

```mermaid
xychart-beta
    title "Task Success Rate (%)"
    x-axis ["Initial", "Improved"]
    y-axis "Success Rate" 0 --> 100
    bar [82.5, 87.5]
```

The initial evaluation achieved 33 successful
tasks out of 40.

Improvements to quantity handling and profile
budget calculations increased the recorded
success rate to 87.5%.

### Evaluation Scope

These results measure the local interpretation
engine and HTTP MCP tools against implemented
evaluation checks.

They do not establish:

- Gemini-specific task success.
- Real-world speech recognition accuracy.
- Performance on every hidden competition test.
- Production network latency.
- Complete semantic correctness.
- Guaranteed absence of all safety violations.

The zero model cost applies to the local,
rule-based evaluation run only.

---

## 🔍 Evaluation Failure Analysis

Remaining failed sample intent IDs:

```text
5, 15, 20, 29, 34
```

### Identified Issues

The supplied catalogue contains no open Biryani
restaurants in Pune or Delhi, and no Dessert
restaurants in Mumbai or Hyderabad.

This affects the expected outcomes of sample
intents 15, 20, 29, and 34.

Genie can offer suitable alternatives when
available, but it requires a separate instruction
before adding an alternative to the cart.

Sample intent 5 requests ten biryanis within
a ₹400 budget while expecting a high-value
confirmation above ₹2,000.

The system prioritizes budget protection instead
of bypassing the user's financial restriction
to satisfy the expected outcome.

The high-value confirmation path is tested
separately through backend and conversation tests.

### Improvements Implemented

- Quantity-aware budget calculation.
- User profile budget validation.
- Multi-turn quantity memory.
- Alternative dish recommendations.
- Clearer unavailable-item responses.
- Read-only request retry handling.
- Improved session recovery.
- Explicit guest and Gemini mode indicators.

---

## 📂 Project Structure

```text
Twiggy/
│
├── app.py
│   └── Commerce backend, MCP tools and HTTP endpoints
│
├── index.html
│   └── Main storefront and Genie interface
│
├── genie.js
│   └── Conversational ordering engine
│
├── seed.py
│   └── Competition dataset initialization
│
├── eval.js
│   └── Automated sample-intent evaluation
│
├── test_app.py
│   └── Backend and commerce tests
│
├── test_accounts.py
│   └── Authentication and account tests
│
├── test_voice.js
│   └── Conversation and ordering logic tests
│
├── client_check.py
│   └── Official MCP SDK verification
│
├── check.sh
│   └── Evaluation execution script
│
├── photos/
│   └── Restaurant and food image assets
│
├── photos.json
│   └── Image source references
│
├── requirements.txt
│   └── Python dependencies
│
├── render.yaml
│   └── Render deployment configuration
│
├── ARCHITECTURE.md
│   └── Technical architecture and design decisions
│
└── README.md
    └── Project documentation
```

---

## 🎨 User Interface and Experience

Twiggy is designed to combine a familiar food
delivery experience with conversational AI.

### Storefront Features

- Modern restaurant discovery interface.
- Food and restaurant image cards.
- Cuisine-based browsing.
- Location selection.
- Search bar for restaurants and dishes.
- Dietary and budget filters.
- Restaurant menu pages.
- Shopping cart.
- Checkout review.
- Order history.
- Integrated Genie assistant.
- Voice input and spoken responses.
- Responsive layouts.
- Improved checkout text contrast.
- Clearer network and session error messages.

The objective is to reduce friction between
discovering food and completing an order.

---

## 💎 What Makes Twiggy Different?

| Traditional Ordering | Twiggy |
|---|---|
| Manual menu browsing | Conversational food discovery |
| Multiple search filters | Natural-language requirements |
| Manual quantity selection | Supported conversational cart updates |
| Manual budget calculation | Automated budget validation |
| Text-based navigation | Voice and text interaction |
| Application-specific ordering | Standardized MCP commerce tools |
| Manual dietary checking | Backend dietary restrictions |
| Manual allergen checking | Dataset-based allergen validation |
| Conventional checkout | Explicit confirmation-based AI checkout |

Twiggy demonstrates how AI assistants can
interact with commerce platforms through
structured tools while preserving user
control over important decisions.

---

## 🌍 Accessibility and Social Impact

Twiggy's voice-enabled experience aims to
make digital food ordering more accessible.

Potential beneficiaries include:

- Elderly users.
- Users who find typing difficult.
- Users with limited digital literacy.
- Users who prefer conversational interfaces.
- Users with specific dietary requirements.
- Users managing strict food budgets.

The combination of voice, text, and visual
ordering provides multiple ways to interact
with the same platform.

---

## 🔒 Security and Privacy

Twiggy incorporates the following security
and privacy considerations:

- Server-side API credential management.
- Bearer-token authentication for MCP tools.
- User-specific cart and order access.
- Backend confirmation validation.
- Expiring confirmation IDs.
- Dietary and allergen restrictions.
- Budget validation.
- Explicit consent before order placement.
- Controlled handling of untrusted menu data.
- Microphone permission requirements.
- Location permission requirements.
- Avoidance of automatic retries for uncertain
  order-placement requests.

Browser speech recognition may process audio
through the browser provider's speech service.

The application is a competition prototype
and has not undergone a complete production
security audit.

---

## ⚠️ Current Limitations

Twiggy is a functional competition prototype,
not a commercial food delivery service.

Current limitations include:

- Orders and delivery statuses are simulated.
- Real merchant order placement is not integrated.
- Real-time restaurant discovery does not provide
  guaranteed live menu prices or delivery availability.
- Gemini assists interpretation rather than controlling
  every MCP tool decision autonomously.
- Browser speech accuracy depends on the browser,
  microphone, language, and network conditions.
- Hindi and Hinglish understanding is partial.
- Supabase production persistence is not yet integrated.
- Payment processing is not implemented.
- Five sample evaluation cases remain unresolved.
- Fully streamed LLM responses are not implemented.
- Restaurant image licensing must be reviewed
  before commercial use.

No real payment information should be entered.

---

## 🗺️ Future Roadmap

### Phase 1 — Core Commerce and MCP

- [x] Restaurant and dish catalogue
- [x] User authentication
- [x] User preferences
- [x] Shopping cart
- [x] Order preview and confirmation
- [x] Eight MCP tools
- [x] Simulated order tracking
- [x] Backend safety checks

### Phase 2 — Conversational AI

- [x] Genie conversation interface
- [x] Natural-language food ordering
- [x] Supported multi-turn conversations
- [x] Quantity memory
- [x] Alternative recommendations
- [x] Gemini-assisted interpretation
- [x] Browser voice input and output
- [ ] Fully autonomous LLM tool selection
- [ ] Advanced multilingual conversations
- [ ] Long-term preference memory
- [ ] Fully streaming AI responses

### Phase 3 — Restaurant Discovery and Experience

- [x] Location-based restaurant discovery
- [x] Dwarka restaurant references
- [x] Restaurant image cards
- [x] Optional Google Places integration
- [ ] Real-time merchant menu synchronization
- [ ] Live restaurant availability integration
- [ ] Real merchant delivery integration

### Phase 4 — Production Infrastructure

- [x] GitHub source repository
- [x] Render deployment configuration
- [x] Hosted application
- [x] Automated evaluation scripts
- [ ] Supabase database integration
- [ ] Persistent cloud user and order history
- [ ] Production security hardening
- [ ] Complete hidden-test verification

### Phase 5 — Advanced Features

- [ ] UPI and Paytm payment integration
- [ ] Debit and credit card payments
- [ ] Cash on delivery workflow
- [ ] Razorpay payment gateway
- [ ] Shared group ordering
- [ ] Personalized food recommendations
- [ ] Time-based recommendations
- [ ] Weather-based recommendations
- [ ] Restaurant partner dashboard
- [ ] Delivery partner dashboard
- [ ] Real-time GPS delivery tracking
- [ ] Mobile application

---

## 🏆 Competition Highlights

- AI-assisted conversational food ordering.
- Voice-enabled commerce interface.
- Eight authenticated MCP tools.
- Backend-enforced ordering restrictions.
- Location-aware restaurant discovery.
- Multi-turn quantity handling.
- Explicit order confirmation.
- Additional high-value confirmation.
- Simulated order lifecycle.
- Automated evaluation across 40 sample intents.
- Recorded 87.5% task success rate.
- Zero detected constraint violations in the recorded evaluation.
- Publicly hosted demonstration.
- Reproducible local setup and testing instructions.

---

## 👨‍💻 Developer

### Rudra Pandey

B.Tech — Computer Science and Engineering

GD Goenka University

- AI and Generative AI Enthusiast
- Agentic AI Developer
- Google Student Ambassador
- Hackathon Enthusiast

GitHub: [rudralpha10](https://github.com/rudralpha10)

---

## 🙏 Acknowledgements

- Competition organizers for the problem statement,
  restaurant dataset, and evaluation intents.
- Model Context Protocol and its open-source SDK.
- Google Gemini and Google AI Studio.
- OpenStreetMap contributors.
- Nominatim.
- Render.
- GitHub.
- Browser Web Speech API.

---

## 📢 Disclaimer

Twiggy is developed for educational, demonstration,
and hackathon purposes.

Restaurant names and brands belong to their
respective owners. Twiggy is not affiliated with
Swiggy, Zomato, or the restaurant brands displayed
in the application.

All orders, payments, and delivery operations
are simulated unless explicitly stated otherwise.

Third-party images and data remain subject to
their respective ownership and usage terms.

---

<div align="center">

## 🍔 Twiggy + Genie

### The future of food ordering is conversational.

**Less Searching. More Eating.**

Built with AI, MCP, and a vision for intelligent commerce.

⭐ Star this repository if you find the project interesting!

[Live Demo](https://twiggy-genie-u668.onrender.com) •
[Source Code](https://github.com/rudralpha10/Twiggy)

</div>
