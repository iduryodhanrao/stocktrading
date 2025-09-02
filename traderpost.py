import requests
import os
from dotenv import load_dotenv

# Load environment variables from .env file
load_dotenv()

# Replace with your actual TradersPost webhook URL
trading_post_api_key = os.environ.get("TRADING_POST_URL_KEY")
TRADERSPOST_WEBHOOK_URL = f"https://webhooks.traderspost.io/trading/webhook/{trading_post_api_key}"

def place_market_order(ticker, action, price, quantity):
    """Sends a market order signal to TradersPost."""
    payload = {
        "ticker": ticker,
        "action": action,
        "orderType": "limit",
        "limitPrice": price,
        "quantity": quantity
        #"quantityType": "fixed_quantity",
        #"orderType": "market"

    }

    try:
        response = requests.post(TRADERSPOST_WEBHOOK_URL, json=payload)
        response.raise_for_status()  # Raise an exception for bad status codes (4xx or 5xx)
        print(f"Successfully sent {action} order for {quantity} shares of {ticker} at price {price}.")
        print("TradersPost response:", response.json())
    except requests.exceptions.RequestException as e:
        print(f"Error sending order: {e}")

# --- Example Usage ---
# Place a market buy order for 5 shares of AMD
place_market_order("AMD", "buy", 50, 5)