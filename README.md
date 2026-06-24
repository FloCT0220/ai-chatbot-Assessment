# TradeMind AI — Trading Chatbot

A full-stack AI trading assistant with three microservices:

| Layer | Tech | Port |
|---|---|---|
| Frontend | Vue 3 + Vite + Nginx | 80 |
| Backend | Java Spring Boot | 8080 |
| AI Service | Python FastAPI | 8000 |

---

## Architecture

```
Browser → Nginx (port 80)
              ├── Static Vue files   (served by Nginx)
              └── /api/*  →  Spring Boot (port 8080)
                                  └── /api/ai/chat  →  Python FastAPI (port 8000)
```

---

## Quick Start (Docker — recommended)

```bash
# 1. Clone / unzip the project
cd trading-bot

# 2. Build and start all services
docker-compose up --build

# 3. Open your browser
# → http://localhost
```

That's it. All three services start automatically in the correct order.

---

## Toggling Between AI Modes

The Python AI service supports two modes. Open `trading-ai/main.py` and find line ~20:

```python
USE_CLAUDE_API = False  # ← Change this
```

### Mode 1: Rules-Based (Default — no API key needed)
```python
USE_CLAUDE_API = False
```
Works immediately. Provides keyword-based trading advice with no external dependencies.

### Mode 2: Real Anthropic Claude API
```python
USE_CLAUDE_API = True
```

**Also do these two things:**

1. Uncomment `anthropic` in `trading-ai/requirements.txt`:
   ```
   anthropic==0.40.0
   ```

2. Add your API key to `docker-compose.yml` under `trading-ai > environment`:
   ```yaml
   ANTHROPIC_API_KEY: "sk-ant-your-actual-key-here"
   ```

Then rebuild:
```bash
docker-compose up --build
```

The response includes a `"source"` field so you can verify which engine responded:
- `"rules-based"` → keyword engine
- `"claude-api"` → real Claude
- `"rules-based-fallback"` → Claude failed, used fallback automatically

---

## Deploying Online (VPS / Cloud)

### Option A: Any Linux server (DigitalOcean, AWS EC2, GCP, etc.)

```bash
# 1. SSH into your server
ssh user@your-server-ip

# 2. Install Docker & Docker Compose
curl -fsSL https://get.docker.com | sh
sudo apt install docker-compose-plugin -y

# 3. Upload the project (from your local machine)
scp -r trading-bot/ user@your-server-ip:~/

# 4. Start on the server
cd ~/trading-bot
docker-compose up -d --build

# 5. Your app is now live at:
# http://your-server-ip
```

### Option B: Railway / Render (free tier options)
These platforms support Docker Compose or individual Dockerfiles. Point each service to its Dockerfile.

### Getting a Domain + HTTPS
1. Point your domain's DNS A record to your server IP.
2. Install Certbot: `sudo apt install certbot python3-certbot-nginx`
3. Run: `certbot --nginx -d yourdomain.com`

---

## Local Development (without Docker)

Run each service separately:

### Python AI Service
```bash
cd trading-ai
pip install -r requirements.txt
uvicorn main:app --reload --port 8000
```

### Java Backend
```bash
cd trading-backend
./mvnw spring-boot:run
# Runs on http://localhost:8080
```

### Vue Frontend
```bash
cd trading-frontend
npm install
npm run dev
# Runs on http://localhost:5173
# (proxies /api to localhost:8080 via vite.config.js)
```

---

## API Reference

### POST `/api/chat`  (Spring Boot)
```json
// Request
{ "message": "What is a bullish trend?" }

// Response
{
  "reply": "📈 **Bullish Sentiment Detected**...",
  "source": "rules-based"
}
```

### POST `/api/ai/chat`  (Python — internal)
```json
// Request
{ "message": "Explain RSI" }

// Response
{
  "reply": "📊 **RSI (Relative Strength Index)**...",
  "source": "rules-based"
}
```

### GET `/api/health`  (Spring Boot)
```
Trading Backend is running ✅
```

### GET `/health`  (Python)
```json
{ "status": "ok", "ai_mode": "rules-based" }
```

---

## Project Structure

```
trading-bot/
├── docker-compose.yml          ← Orchestrates all services
│
├── trading-ai/                 ← Python FastAPI AI service
│   ├── main.py                 ← AI logic + API toggle
│   ├── requirements.txt        ← Python dependencies
│   └── Dockerfile
│
├── trading-backend/            ← Java Spring Boot
│   ├── src/main/java/com/tradingbot/trading_backend/
│   │   ├── TradingBackendApplication.java
│   │   ├── controller/ChatController.java
│   │   ├── service/AiService.java
│   │   ├── model/{ChatRequest,ChatResponse}.java
│   │   └── config/{CorsConfig,WebClientConfig}.java
│   ├── src/main/resources/application.properties
│   ├── pom.xml
│   └── Dockerfile
│
└── trading-frontend/           ← Vue 3 + Vite
    ├── src/
    │   ├── main.js
    │   ├── App.vue
    │   └── components/
    │       ├── ChatInterface.vue   ← Main chat UI
    │       └── MessageBubble.vue  ← Message rendering
    ├── index.html
    ├── vite.config.js
    ├── nginx.conf              ← Nginx config (proxy + static serving)
    ├── package.json
    └── Dockerfile
```
