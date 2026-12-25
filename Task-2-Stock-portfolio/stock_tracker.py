# Stock Portfolio Tracker

stock_prices = {
    "AAPL": 180,
    "TSLA": 250,
    "GOOG": 150
}

total = 0

print("STOCK PORTFOLIO TRACKER")

while True:
    name = input("\nEnter stock name (or exit): ").upper()

    if name == "EXIT":
        break

    if name in stock_prices:
        quantity = int(input("Enter quantity: "))
        investment = stock_prices[name] * quantity
        total += investment

        print("Stock Price:", stock_prices[name])
        print("Investment:", investment)
    else:
        print("Stock not found!")

print("\nTotal Investment:", total)
