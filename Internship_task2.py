# Stock Portfolio Tracker

# Step 1: Hardcoded stock prices (dictionary)
stock_prices = {
    "AAPL": 180,   # Apple
    "TSLA": 250,   # Tesla
    "GOOGL": 140,  # Alphabet
    "AMZN": 135,   # Amazon
    "MSFT": 320    # Microsoft
}

# Step 2: Ask user for their portfolio
portfolio = {}
print("Available stocks:", ", ".join(stock_prices.keys()))

while True:
    stock = input("Enter stock symbol (or 'done' to finish): ").upper()
    if stock == "DONE":
        break
    if stock not in stock_prices:
        print("Stock not available. Try again.")
        continue
    qty = int(input(f"Enter quantity for {stock}: "))
    portfolio[stock] = portfolio.get(stock, 0) + qty

# Step 3: Calculate total investment
total_value = 0
print("\nYour Portfolio:")
for stock, qty in portfolio.items():
    value = stock_prices[stock] * qty
    total_value += value
    print(f"{stock} - {qty} shares @ ${stock_prices[stock]} each = ${value}")

print("\nTotal Investment Value = $", total_value)

# Step 4: (Optional) Save result in a text file
save = input("Do you want to save results in a file? (yes/no): ").lower()
if save == "yes":
    with open("portfolio.txt", "w") as f:
        f.write("Your Portfolio:\n")
        for stock, qty in portfolio.items():
            value = stock_prices[stock] * qty
            f.write(f"{stock} - {qty} shares @ ${stock_prices[stock]} each = ${value}\n")
        f.write(f"\nTotal Investment Value = ${total_value}")
    print("Results saved to portfolio.txt ✅")
