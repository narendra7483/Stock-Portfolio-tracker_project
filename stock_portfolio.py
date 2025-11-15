import json
import yfinance as yf
import os

FILE = "portfolio.json"


# ---------------- Load / Save Portfolio ----------------
def load_portfolio():
    if not os.path.exists(FILE):
        return []
    with open(FILE, "r") as f:
        return json.load(f)


def save_portfolio(portfolio):
    with open(FILE, "w") as f:
        json.dump(portfolio, f, indent=4)


# ---------------- Fetch Live Price ----------------
def fetch_price(symbol):
    try:
        stock = yf.Ticker(symbol)
        price = stock.history(period="1d")["Close"].iloc[-1]
        return round(float(price), 2)
    except:
        return 0


# ---------------- Add Stock ----------------
def add_stock():
    symbol = input("Enter stock symbol (e.g., AAPL): ").upper()
    quantity = int(input("Enter quantity: "))

    portfolio = load_portfolio()

    portfolio.append({"symbol": symbol, "quantity": quantity})
    save_portfolio(portfolio)

    print("Stock added successfully!")


# ---------------- Delete Stock ----------------
def delete_stock():
    symbol = input("Enter symbol to delete: ").upper()
    portfolio = load_portfolio()

    portfolio = [s for s in portfolio if s["symbol"] != symbol]
    save_portfolio(portfolio)

    print("Stock deleted!")


# ---------------- View Portfolio ----------------
def view_portfolio():
    portfolio = load_portfolio()

    if not portfolio:
        print("\nPortfolio is empty.\n")
        return

    print("\nYour Portfolio:\n")
    print("{:<10} {:<10} {:<10} {:<10}".format("Symbol", "Qty", "Price", "Total"))

    total_value = 0

    for stock in portfolio:
        symbol = stock["symbol"]
        qty = stock["quantity"]
        price = fetch_price(symbol)
        total = round(price * qty, 2)

        total_value += total

        print("{:<10} {:<10} {:<10} {:<10}".format(symbol, qty, price, total))

    print("\nTotal Portfolio Value: $", round(total_value, 2), "\n")


# ---------------- Main Menu ----------------
def main():
    while True:
        print("========== STOCK PORTFOLIO TRACKER ==========")
        print("1. Add Stock")
        print("2. Delete Stock")
        print("3. View Portfolio")
        print("4. Exit")

        choice = input("Choose an option: ")

        if choice == "1":
            add_stock()
        elif choice == "2":
            delete_stock()
        elif choice == "3":
            view_portfolio()
        elif choice == "4":
            print("Goodbye!")
            break
        else:
            print("Invalid choice. Try again.")


if __name__ == "__main__":
    main()
