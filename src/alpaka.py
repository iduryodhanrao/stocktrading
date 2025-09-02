import os
from alpaca.trading.client import TradingClient
#from alpaca.trading.requests import MarketOrderRequest
from alpaca.trading.requests import LimitOrderRequest
from alpaca.trading.requests import GetOrdersRequest
from alpaca.trading.enums import OrderSide, TimeInForce, QueryOrderStatus
from dotenv import load_dotenv

# Load environment variables from .env file
load_dotenv()
# --- SECURITY WARNING ---
# For production code, never hardcode your API keys.
# Use environment variables or a secure vault.
# For this example, you can set them here for testing purposes.
# Example:
# export APCA_API_KEY_ID="your_api_key_id"
# export APCA_API_SECRET_KEY="your_secret_key"
# Alternatively, set them in your script for testing only:
#
# alpaca_api_key = "your_api_key_id"
# alpaca_secret_key = "your_secret_key"
#
# Replace the placeholder values below with your actual keys
# To retrieve them securely:
alpaca_api_key = os.environ.get("APCA_API_KEY_ID")
alpaca_secret_key = os.environ.get("APCA_API_SECRET_KEY")
#alpaca_api_key = "PKC0RNHBYXPT9QMI5FD4"
#alpaca_secret_key = "AFqpEvnm6i4dSPqK8LgswKwD5wy01xAJ14aKhg0q"


if not alpaca_api_key or not alpaca_secret_key:
    print("Please set your Alpaca API Key ID and Secret Key in your environment variables.")
    exit()

# Initialize the TradingClient for paper trading
# The `paper=True` argument specifies a paper trading account
client = TradingClient(alpaca_api_key, alpaca_secret_key, paper=True)

def place_limit_order(symbol, side, quantity, limit_price):
    """
    Places a limit order for a specified stock and quantity.
    
    Args:
        symbol (str): The stock ticker symbol (e.g., "AAPL").
        side (OrderSide): The side of the order (e.g., OrderSide.BUY or OrderSide.SELL).
        quantity (int): The number of shares to trade.
        limit_price (float): The specific price at which to execute the order.
    """
    try:
        # Define the limit order request
        limit_order_data = LimitOrderRequest(
            symbol=symbol,
            qty=quantity,
            side=side,
            time_in_force=TimeInForce.DAY,  # Order is good for the day
            limit_price=limit_price
        )
        
        # Submit the order to Alpaca
        submission_response = client.submit_order(order_data=limit_order_data)
        
        print(f"Order submitted successfully!")
        print(f"Order ID: {submission_response.id}")
        print(f"Order Status: {submission_response.status.value}")
        print(f"Symbol: {submission_response.symbol}")
        print(f"Side: {submission_response.side.value}")
        print(f"Quantity: {submission_response.qty}")
        print(f"Limit Price: {submission_response.limit_price}")

    except Exception as e:
        print(f"An error occurred while placing the order: {e}")

# --- Example Usage ---
# Place a limit buy order for 5 shares of AAPL at $220.00
print("Attempting to place a limit buy order for 5 shares of AAPL at $220.00...")
place_limit_order("AAPL", OrderSide.BUY, 5, 120.00)

# Place a limit sell order for 2 shares of AAPL at $230.50
#print("\nAttempting to place a limit sell order for 2 shares of AAPL at $230.50...")
#place_limit_order("AAPL", OrderSide.SELL, 2, 130.50)



# params to filter orders by
request_params = GetOrdersRequest(
                    status=QueryOrderStatus.OPEN,
                    side=OrderSide.BUY
                 )

# orders that satisfy params
orders = client.get_orders(filter=request_params)
print(orders)