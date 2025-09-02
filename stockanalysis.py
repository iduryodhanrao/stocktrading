import requests
import os
import textwrap
import pprint 

import pandas as pd
import matplotlib.pyplot as plt
from dotenv import load_dotenv

# Load environment variables from .env file
load_dotenv()

def get_stock_news(ticker, api_key):
    """
    Fetches financial news related to a specific stock ticker using the Alpha Vantage API.

    Args:
        ticker (str): The stock ticker symbol (e.g., "AAPL").
        api_key (str): Your Alpha Vantage API key.

    Returns:
        dict: A dictionary containing the news feed, or None if the request failed.
    """
    url = "https://www.alphavantage.co/query"
    params = {
        "function": "NEWS_SENTIMENT",
        "tickers": ticker,
        "topics": "technology,finance",  # Specify relevant topics
        "apikey": api_key
    }
    
    try:
        response = requests.get(url, params=params)
        response.raise_for_status()  # Raise an exception for bad status codes
        return response.json()
    except requests.exceptions.RequestException as e:
        print(f"Error fetching news: {e}")
        return None

def get_topnews(api_key):
    url = f"https://www.alphavantage.co/query?function=TOP_GAINERS_LOSERS&apikey={api_key}"
    r = requests.get(url)
    data = r.json()
    #print(data)
    return data

def plot_top_gainers_losers_single_canvas(data):
    """
    Parses JSON data for top gainers and losers and plots two bar charts
    on a single canvas.

    Args:
        data (dict): The JSON data returned by the Alpha Vantage TOP_GAINERS_LOSERS API.
    """
    if not data or "top_gainers" not in data or "top_losers" not in data:
        print("Invalid or empty data provided.")
        return

    # Extract gainers data
    gainers = data["top_gainers"]
    gainers_df = pd.DataFrame(gainers)
    # Ensure columns are numeric for plotting
    gainers_df['change_percentage'] = gainers_df['change_percentage'].str.rstrip('%').astype(float)

    # Extract losers data
    losers = data["top_losers"]
    losers_df = pd.DataFrame(losers)
    # Ensure columns are numeric for plotting
    losers_df['change_percentage'] = losers_df['change_percentage'].str.rstrip('%').astype(float)

    # --- Plotting both charts on a single canvas ---
    # Create a figure with two subplots side by side (1 row, 2 columns)
    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(15, 6))
    fig.suptitle('Top 20 Gainers and Losers', fontsize=16, y=1.02)

    # Plotting Top Gainers on the first subplot (ax1)
    ax1.bar(gainers_df['ticker'], gainers_df['change_percentage'], color='green')
    ax1.set_xlabel('Stock Ticker')
    ax1.set_ylabel('Percentage Change (%)')
    ax1.set_title('Top 20 Gainers')
    ax1.set_xticklabels(gainers_df['ticker'], rotation=45, ha='right')  # Corrected line
    ax1.grid(axis='y', linestyle='--', alpha=0.7)

    # Plotting Top Losers on the second subplot (ax2)
    ax2.bar(losers_df['ticker'], losers_df['change_percentage'], color='red')
    ax2.set_xlabel('Stock Ticker')
    ax2.set_ylabel('Percentage Change (%)')
    ax2.set_title('Top 20 Losers')
    ax2.set_xticklabels(losers_df['ticker'], rotation=45, ha='right')  # Corrected line
    ax2.grid(axis='y', linestyle='--', alpha=0.7)

    plt.tight_layout()  # Adjusts plot to ensure all labels fit
    plt.show()

# --- Main execution ---
if __name__ == "__main__":
    # --- SECURITY WARNING ---
    # Store your API key securely. Never hardcode it in production.
    # A simple way for testing is to set it as an environment variable:
    # export ALPHAVANTAGE_API_KEY="YOUR_API_KEY"
    api_key = os.environ.get("ALPHAVANTAGE_API_KEY")

    if api_key == "YOUR_API_KEY":
        print("Please replace 'YOUR_API_KEY' with your actual Alpha Vantage API key.")
    else:
        # Example: Get news for Apple (AAPL)
        #stock_ticker = "TSLA"
        #news_feed = get_stock_news(stock_ticker, api_key)
        #pprint.pprint(news_feed, indent=4, width=80 )
        #display_news(news_feed)
        
        top = get_topnews(api_key)
        #pprint.pprint(top, indent=4, width=80 )
        plot_top_gainers_losers_single_canvas(top)
