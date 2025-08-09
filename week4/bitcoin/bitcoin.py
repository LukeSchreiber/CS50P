import sys
import requests

def main():
    if len(sys.argv) != 2:
        sys.exit("Missing command-line argument")
    try:
        amount = float(sys.argv[1])
    except ValueError:
        sys.exit("Command-line argument is not a number")


    API_KEY = "2f136b8989d3802792b84b05c1f7131e5defd96d28c757062523f032b6ccbd65"

    url = f"https://rest.coincap.io/v3/assets/bitcoin?apiKey={API_KEY}"

    #Current BTC price (USD)
    try:
        resp = requests.get(url, timeout=10)
        resp.raise_for_status()
        data = resp.json()
        price_usd = float(data["data"]["priceUsd"])
    except (requests.RequestException, KeyError, ValueError):
        sys.exit("Error fetching price")

    cost = amount * price_usd
    print(f"${cost:,.4f}")

if __name__ == "__main__":
    main()
