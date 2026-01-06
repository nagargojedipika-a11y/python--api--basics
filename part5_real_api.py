"""
Part 5: Real-World APIs - Weather & Crypto Dashboard
====================================================
Difficulty: Advanced

Learn:
- Working with multiple real APIs
- Data formatting and presentation
- Building a simple CLI dashboard
- Using environment variables for API keys (optional)
"""

import requests
from datetime import datetime


# City coordinates (latitude, longitude)
CITIES = {
    "delhi": (28.6139, 77.2090),
    "mumbai": (19.0760, 72.8777),
    "bangalore": (12.9716, 77.5946),
    "chennai": (13.0827, 80.2707),
    "kolkata": (22.5726, 88.3639),
    "hyderabad": (17.3850, 78.4867),
    "new york": (40.7128, -74.0060),
    "london": (51.5074, -0.1278),
    "tokyo": (35.6762, 139.6503),
    "sydney": (-33.8688, 151.2093),
    "pune": (18.5204, 73.8567),
    "nagpur": (21.1458, 79.0882),
    "jaipur": (26.9124, 75.7873),
    "dubai": (25.2048, 55.2708),
    "singapore": (1.3521, 103.8198),
}

# Popular cryptocurrencies
CRYPTO_IDS = {
    "bitcoin": "btc-bitcoin",
    "ethereum": "eth-ethereum",
    "dogecoin": "doge-dogecoin",
    "cardano": "ada-cardano",
    "solana": "sol-solana",
    "ripple": "xrp-xrp",
}


def get_weather(city_name):
    """
    Fetch weather data using Open-Meteo API (FREE, no API key needed).
    """
    city_lower = city_name.lower().strip()

    if city_lower not in CITIES:
        print(f"\nCity '{city_name}' not found.")
        print(f"Available cities: {', '.join(CITIES.keys())}")
        return None

    lat, lon = CITIES[city_lower]

    url = "https://api.open-meteo.com/v1/forecast"
    params = {
        "latitude": lat,
        "longitude": lon,
        "current_weather": True,
        "hourly": "temperature_2m,relative_humidity_2m",
        "timezone": "auto"
    }

    try:
        response = requests.get(url, params=params, timeout=10)
        response.raise_for_status()
        return response.json()
    except requests.RequestException as e:
        print(f"Error fetching weather: {e}")
        return None


def display_weather(city_name):
    """Display formatted weather information."""
    data = get_weather(city_name)

    if not data:
        return

    current = data["current_weather"]

    print(f"\n{'=' * 40}")
    print(f"  Weather in {city_name.title()}")
    print(f"{'=' * 40}")
    print(f"  Temperature: {current['temperature']}°C")
    print(f"  Wind Speed: {current['windspeed']} km/h")
    print(f"  Wind Direction: {current['winddirection']}°")

    # Weather condition codes
    weather_codes = {
        0: "Clear sky",
        1: "Mainly clear", 2: "Partly cloudy", 3: "Overcast",
        45: "Foggy", 48: "Depositing rime fog",
        51: "Light drizzle", 53: "Moderate drizzle", 55: "Dense drizzle",
        61: "Slight rain", 63: "Moderate rain", 65: "Heavy rain",
        71: "Slight snow", 73: "Moderate snow", 75: "Heavy snow",
        95: "Thunderstorm",
    }

    code = current.get("weathercode", 0)
    condition = weather_codes.get(code, "Unknown")
    print(f"  Condition: {condition}")
    print(f"{'=' * 40}")


def get_crypto_price(coin_name):
    """
    Fetch crypto data using CoinPaprika API (FREE, no API key needed).
    """
    coin_lower = coin_name.lower().strip()

    # Map common name to API ID
    coin_id = CRYPTO_IDS.get(coin_lower, coin_lower)

    url = f"https://api.coinpaprika.com/v1/tickers/{coin_id}"

    try:
        response = requests.get(url, timeout=10)
        response.raise_for_status()
        return response.json()
    except requests.RequestException as e:
        print(f"Error fetching crypto data: {e}")
        return None


def display_crypto(coin_name):
    """Display formatted crypto information."""
    data = get_crypto_price(coin_name)

    if not data:
        print(f"\nCoin '{coin_name}' not found.")
        print(f"Available: {', '.join(CRYPTO_IDS.keys())}")
        return

    usd = data["quotes"]["USD"]

    print(f"\n{'=' * 40}")
    print(f"  {data['name']} ({data['symbol']})")
    print(f"{'=' * 40}")
    print(f"  Price: ${usd['price']:,.2f}")
    print(f"  Market Cap: ${usd['market_cap']:,.0f}")
    print(f"  24h Volume: ${usd['volume_24h']:,.0f}")
    print(f"  ")
    print(f"  1h Change:  {usd['percent_change_1h']:+.2f}%")
    print(f"  24h Change: {usd['percent_change_24h']:+.2f}%")
    print(f"  7d Change:  {usd['percent_change_7d']:+.2f}%")
    print(f"{'=' * 40}")


def get_top_cryptos(limit=5):
    """Fetch top cryptocurrencies by market cap."""
    url = "https://api.coinpaprika.com/v1/tickers"
    params = {"limit": limit}

    try:
        response = requests.get(url, params=params, timeout=10)
        response.raise_for_status()
        return response.json()
    except requests.RequestException as e:
        print(f"Error: {e}")
        return None


def display_top_cryptos():
    """Display top 5 cryptocurrencies."""
    data = get_top_cryptos(5)

    if not data:
        return

    print(f"\n{'=' * 55}")
    print(f"  Top 5 Cryptocurrencies by Market Cap")
    print(f"{'=' * 55}")
    print(f"  {'Rank':<6}{'Name':<15}{'Price':<15}{'24h Change'}")
    print(f"  {'-' * 50}")

    for coin in data:
        usd = coin["quotes"]["USD"]
        change = usd["percent_change_24h"]
        change_str = f"{change:+.2f}%"

        print(f"  {coin['rank']:<6}{coin['name']:<15}${usd['price']:>12,.2f}  {change_str}")

    print(f"{'=' * 55}")

def compare_cryptos():
    print("\nenter crypto names separated by comma")
    print(f"Available:{','.join(CRYPTO_IDS.keys())}")
    coins=input("example:bitcoin,etherum,solana\n>").lower().split(",")
    print(f"\n{'='*55}")
    print(f"{'crypto':<15}{'price($)':<15}{'24h change'}")
    print(f"{'-'*55}")

    for coin in coins:
        coin =coin.strip()
        data=get_crypto_price(coin)
        if not data:
            continue
        usd=data["quotes"]["USD"]
        print(f"{data['name']:<15}${usd['price']:<14,.2f}{usd['percent_change_24h']:+.2f}%")
    print(f"{'='*55}")

def create_post():
    print("\n=== Create a Post ===\n")

    title = input("Enter title: ")
    body = input("Enter body: ")

    url = "https://jsonplaceholder.typicode.com/posts"
    payload = {
        "title": title,
        "body": body,
        "userId": 1
    }

    response = requests.post(url, json=payload)

    if response.status_code == 201:
        print("\nPost created successfully!")
        print(response.json())
    else:
        print("Failed to create post.")



import json

def save_to_json(filename, data):
    """
    Save API response data to a JSON file.
    """
    try:
        with open(filename, "w", encoding="utf-8") as f:
            json.dump(data, f, indent=2)
        print(f"\nData successfully saved to '{filename}'")
    except Exception as e:
        print(f"Error saving file: {e}")

def save_weather_data(city):
    data = get_weather(city)

    if not data:
        print("No weather data to save.")
        return

    filename = f"weather_{city.lower()}.json"
    save_to_json(filename, data)

import os
import requests


# Read API key from environment variable
API_KEY = os.environ.get("OPENWEATHER_API_KEY")


def get_weather_openweather(city):
    """
    Fetch and display current weather using OpenWeatherMap API.
    """

    # Check API key
    if not API_KEY:
        print("ERROR: OpenWeather API key not found.")
        print("Please set environment variable: OPENWEATHER_API_KEY")
        return

    url = "https://api.openweathermap.org/data/2.5/weather"
    params = {
    "q": f"{city},in",
    "appid": API_KEY,
    "units": "metric"
   }

    try:
        response = requests.get(url, params=params, timeout=10)
        response.raise_for_status()
        data = response.json()

    except requests.exceptions.HTTPError:
        print("ERROR: City not found or invalid API key.")
        return

    except requests.exceptions.RequestException as e:
        print(f"Network error: {e}")
        return

    # Display output
    print("\n" + "=" * 35)
    print(f" Weather in {data['name']}")
    print("=" * 35)
    print(f" Temperature : {data['main']['temp']} °C")
    print(f" Humidity    : {data['main']['humidity']} %")
    print(f" Feels Like  : {data['main']['feels_like']} °C")
    print(f" Condition   : {data['weather'][0]['description'].title()}")
    print("=" * 35)




def dashboard():
    """Interactive dashboard combining weather and crypto."""
    print("\n" + "=" * 50)
    print("   Real-World API Dashboard")
    print(f"   {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}")
    print("=" * 50)

    while True:
        print("\nOptions:")
        print("  1. Check Weather")
        print("  2. Check Crypto Price")
        print("  3. View Top 5 Cryptos")
        print("  4. Quick Dashboard (Delhi + Bitcoin)")
        print("  5. Exit")
        print("  6. Compare Cryptos")
        print("  7. Create a Post (POST API)")
        print("  8. Save Weather Data to JSON")
        print("  9. weather of city")

        choice = input("\nSelect (1-9): ").strip()

        if choice == "1":
            print(f"\nAvailable: {', '.join(CITIES.keys())}")
            city = input("Enter city name: ")
            display_weather(city)

        elif choice == "2":
            print(f"\nAvailable: {', '.join(CRYPTO_IDS.keys())}")
            coin = input("Enter crypto name: ")
            display_crypto(coin)

        elif choice == "3":
            display_top_cryptos()

        elif choice == "4":
            display_weather("delhi")
            display_crypto("bitcoin")

        elif choice == "5":
            print("\nGoodbye! Happy coding!")
            break

        elif choice == "6":
            compare_cryptos()

        elif choice == "7":
            create_post()

        elif choice == "8":
           city = input("Enter city name: ")
           save_weather_data(city)

        elif choice == "9":
            city=input("enter city name:")
            get_weather_openweather(city)

        else:
            print("Invalid option. Try again.")


if __name__ == "__main__":
    dashboard()


# --- CHALLENGE EXERCISES ---
#
# Exercise 1: Add more cities to the CITIES dictionary
#             Find coordinates at: https://www.latlong.net/
#
# Exercise 2: Create a function that compares prices of multiple cryptos
#             Display them in a formatted table
#
# Exercise 3: Add POST request example
#             Use: https://jsonplaceholder.typicode.com/posts
#             Send: requests.post(url, json={"title": "My Post", "body": "Content"})
#
# Exercise 4: Save results to a JSON file
#             import json
#             with open("results.json", "w") as f:
#                 json.dump(data, f, indent=2)
#
# Exercise 5: Add API key support for OpenWeatherMap
#             Sign up at: https://openweathermap.org/api
#             Use environment variables:
#             import os
#             api_key = os.environ.get("OPENWEATHER_API_KEY")
