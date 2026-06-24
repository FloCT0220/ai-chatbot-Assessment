from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel
import uvicorn
import os

# ─────────────────────────────────────────────────────────────────────────────
# TOGGLE: Set USE_CLAUDE_API = True to use the real Anthropic Claude API.
#         Set USE_CLAUDE_API = False to use the built-in rules-based engine.
#
#         When USE_CLAUDE_API = True, you must also set the environment variable:
#           ANTHROPIC_API_KEY=your_key_here
#         You can do this in docker-compose.yml or a .env file.
# ─────────────────────────────────────────────────────────────────────────────
USE_CLAUDE_API = False  # <--- FLIP THIS TO True to use real Claude API


# ── Conditionally import the Anthropic SDK ───────────────────────────────────
if USE_CLAUDE_API:
    try:
        import anthropic
        claude_client = anthropic.Anthropic(api_key=os.getenv("ANTHROPIC_API_KEY"))
    except ImportError:
        print("WARNING: anthropic package not installed. Falling back to rules-based engine.")
        USE_CLAUDE_API = False
        claude_client = None
else:
    claude_client = None


app = FastAPI(
    title="Trading AI Assistant Service",
    description="Microservice that provides AI-powered trading advice.",
    version="1.0.0"
)

# Allow all origins (tighten in production)
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)


class TradingQuery(BaseModel):
    message: str


# ── Rules-based fallback engine ───────────────────────────────────────────────
def rules_based_response(message: str) -> str:
    """Simple keyword-driven trading advice. Always available, no API key needed."""
    msg = message.strip().lower()

    if any(k in msg for k in ["bull", "uptrend", "bullish", "buy signal", "long"]):
        return (
            "📈 **Bullish Sentiment Detected**\n\n"
            "In a confirmed uptrend, consider the following:\n"
            "- Look for pullbacks to the **50-day EMA** or key support levels as entry points.\n"
            "- Use a **stop-loss just below the most recent swing low** to limit downside.\n"
            "- Confirm momentum with RSI staying above 50 and MACD holding bullish crossover.\n\n"
            "Always manage your position size — risk no more than **1–2% of your portfolio** per trade."
        )
    elif any(k in msg for k in ["bear", "downtrend", "bearish", "sell signal", "short"]):
        return (
            "📉 **Bearish Sentiment Detected**\n\n"
            "During a downtrend, consider defensive positioning:\n"
            "- Avoid catching a falling knife — wait for **lower-high rejections** near resistance.\n"
            "- Shorting opportunities appear near **resistance zones** or broken support turned resistance.\n"
            "- Consider **hedging** long positions with inverse ETFs or put options.\n\n"
            "Capital preservation is the priority in bearish markets."
        )
    elif any(k in msg for k in ["risk", "stop loss", "stop-loss", "position size", "portfolio"]):
        return (
            "🛡️ **Risk Management Fundamentals**\n\n"
            "Sound risk management separates professional traders from gamblers:\n"
            "- **Rule of 1–2%:** Never risk more than 1–2% of your total account on any single trade.\n"
            "- Set your **stop-loss before entering** a position, not after.\n"
            "- Use the formula: `Position Size = (Account Risk $) / (Entry − Stop Loss)`\n"
            "- Maintain a **risk-to-reward ratio of at least 1:2** on every trade.\n\n"
            "Consistent application of these rules is what keeps you in the game long-term."
        )
    elif any(k in msg for k in ["rsi", "relative strength"]):
        return (
            "📊 **RSI (Relative Strength Index)**\n\n"
            "RSI is a momentum oscillator ranging from 0 to 100:\n"
            "- **Above 70** → Overbought — potential reversal or pullback incoming.\n"
            "- **Below 30** → Oversold — potential bounce or reversal incoming.\n"
            "- In strong trends, RSI can remain overbought/oversold for extended periods.\n\n"
            "Best used in combination with price action and other indicators, not in isolation."
        )
    elif any(k in msg for k in ["macd", "moving average convergence"]):
        return (
            "📊 **MACD (Moving Average Convergence Divergence)**\n\n"
            "MACD measures trend direction and momentum:\n"
            "- **Bullish crossover:** MACD line crosses above signal line → potential buy.\n"
            "- **Bearish crossover:** MACD line crosses below signal line → potential sell.\n"
            "- **Histogram:** Expanding bars = strengthening momentum; shrinking = weakening.\n\n"
            "MACD lags price action, so combine with RSI and volume for confirmation."
        )
    elif any(k in msg for k in ["support", "resistance", "level", "zone"]):
        return (
            "🔲 **Support & Resistance Levels**\n\n"
            "S&R levels are the backbone of technical analysis:\n"
            "- **Support** is a price floor where buying pressure historically exceeds selling.\n"
            "- **Resistance** is a price ceiling where selling pressure historically exceeds buying.\n"
            "- When support breaks, it often **flips to resistance** (and vice versa).\n\n"
            "Look for multiple timeframe confluence — a level that appears on daily and weekly charts "
            "carries significantly more weight."
        )
    elif any(k in msg for k in ["crypto", "bitcoin", "btc", "ethereum", "eth"]):
        return (
            "₿ **Cryptocurrency Trading**\n\n"
            "Crypto markets operate 24/7 and are highly volatile:\n"
            "- Apply **strict position sizing** — volatility is extreme compared to equities.\n"
            "- Watch Bitcoin dominance as a macro indicator for altcoin strength.\n"
            "- Key drivers: on-chain metrics, exchange inflows/outflows, regulatory news, and BTC halving cycles.\n\n"
            "Never invest more in crypto than you can afford to lose entirely."
        )
    elif any(k in msg for k in ["forex", "currency", "fx", "usd", "eur", "gbp"]):
        return (
            "💱 **Forex Trading**\n\n"
            "The forex market is the world's largest and most liquid:\n"
            "- Focus on **major pairs** (EUR/USD, GBP/USD, USD/JPY) for tighter spreads.\n"
            "- Monitor **central bank decisions**, CPI, NFP, and GDP releases as key catalysts.\n"
            "- Use proper leverage — high leverage is a double-edged sword; many prop firms cap at 1:30.\n\n"
            "Keep a trading journal and review your setups weekly."
        )
    else:
        return (
            f"💬 **Trading Analysis for: \"{message}\"**\n\n"
            "Before executing any trade, a systematic approach is essential:\n\n"
            "1. **Define your thesis** — Why are you entering this trade? What's the catalyst?\n"
            "2. **Identify key levels** — Where is support, resistance, and your invalidation point?\n"
            "3. **Check multiple timeframes** — Align your trade with the higher-timeframe trend.\n"
            "4. **Combine indicators** — Use RSI, MACD, volume, and price action together.\n"
            "5. **Set your risk first** — Determine stop-loss and target before entry.\n\n"
            "Ask me about specific topics: **RSI, MACD, support/resistance, risk management, "
            "bull/bear trends, crypto, or forex** for more targeted advice."
        )


# ── Real Claude API engine ────────────────────────────────────────────────────
def claude_api_response(message: str) -> str:
    """Uses the real Anthropic Claude API for intelligent, context-aware trading advice."""
    system_prompt = (
        "You are an expert trading assistant with deep knowledge of technical analysis, "
        "fundamental analysis, risk management, and market psychology. "
        "Provide clear, actionable, and responsible trading advice. "
        "Always remind users to manage risk and that past performance does not guarantee future results. "
        "Format responses with markdown — use headers, bullet points, and bold for key terms. "
        "Keep responses focused, practical, and under 300 words."
    )

    response = claude_client.messages.create(
        model="claude-sonnet-4-6",  # You can change to claude-opus-4-6 for more powerful responses
        max_tokens=512,
        system=system_prompt,
        messages=[{"role": "user", "content": message}]
    )
    return response.content[0].text


# ── Main endpoint ─────────────────────────────────────────────────────────────
@app.post("/api/ai/chat")
async def analyze_trading_query(query: TradingQuery):
    """
    Accepts a trading question and returns AI-powered advice.
    Switches between rules-based and real Claude API based on USE_CLAUDE_API flag.
    """
    try:
        if USE_CLAUDE_API and claude_client:
            reply = claude_api_response(query.message)
            source = "claude-api"
        else:
            reply = rules_based_response(query.message)
            source = "rules-based"

        return {
            "reply": reply,
            "source": source  # Helpful for debugging — tells you which engine responded
        }
    except Exception as e:
        # Graceful fallback to rules-based if Claude API fails
        reply = rules_based_response(query.message)
        return {
            "reply": reply,
            "source": "rules-based-fallback",
            "error": str(e)
        }


@app.get("/health")
async def health_check():
    return {
        "status": "ok",
        "ai_mode": "claude-api" if (USE_CLAUDE_API and claude_client) else "rules-based"
    }


if __name__ == "__main__":
    uvicorn.run("main:app", host="0.0.0.0", port=8000, reload=True)
