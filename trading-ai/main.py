from fastapi import FastAPI
from pydantic import BaseModel
import uvicorn

# Initialize the FastAPI application
app = FastAPI(
    title="Trading AI Assistant Service",
    description="Microservice to analyze trading queries and return simulated AI feedback."
)

# Define what incoming JSON data must look like using Pydantic
# This must match the request structure sent from your Java backend
class TradingQuery(BaseModel):
    message: str

# Create an endpoint that accepts POST requests
@app.post("/api/ai/chat")
async def analyze_trading_query(query: TradingQuery):
    user_message = query.message.strip().lower()
    
    # Simple simulated rules-based AI engine to analyze key trading keywords
    # This acts as our mock AI brain for the assessment
    if "bull" in user_message or "uptrend" in user_message:
        ai_reply = (
            "📈 Bullish sentiment detected. In a strong uptrend, look for pullbacks "
            "to established support levels or moving averages (like the 50-day EMA) "
            "to manage risk. Ensure your stop-loss is placed just below structural support."
        )
    elif "bear" in user_message or "downtrend" in user_message:
        ai_reply = (
            "📉 Bearish sentiment detected. During a downtrend, consider defensive "
            "strategies. Look for short opportunities near resistance zones or "
            "utilize risk management strategies to hedge current spot holdings."
        )
    elif "risk" in user_message or "stop loss" in user_message:
        ai_reply = (
            "🛡️ Risk Management Advice: Never risk more than 1-2% of your total account capital "
            "on a single trade. Always determine your invalidation point (stop-loss) "
            "before entering a position."
        )
    else:
        ai_reply = (
            f"Thank you for asking about '{query.message}'. While I gather deep historical data "
            "for this asset, remember to always combine technical indicators (like RSI or MACD) "
            "with fundamental analysis before executing trades."
        )
        
    # Return standard JSON back to the sender
    return {"reply": ai_reply}

# Entry point to run the app directly using Python
if __name__ == "__main__":
    # Runs the server locally on port 8000
    uvicorn.run("main.py:app", host="127.0.0.1", port=8000, reload=True)
