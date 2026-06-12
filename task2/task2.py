stocks = {
    "AAPL": 180,
    "TSLA": 250,
    "GOOG": 140,
    "MSFT": 330
}

total = 0

for stock, price in stocks.items():
    qty = int(input(f"Enter quantity of {stock}: "))
    total += price * qty

print("\nTotal Investment Value: $", total)

with open("portfolio.txt", "w") as file:
    file.write(f"Total Investment Value: ${total}")

print("Result saved in portfolio.txt")