stocks = {
    "AAPL": 180,
    "TSLA": 250,
    "GOOGL": 150,
    "AMZN": 200
}

total_investment = 0

print("Welcome to Stock Portfolio Tracker!")

while True:
    stock_name = input("Enter stock name (or done to finish): ").upper()

    if stock_name == "DONE":
        break

    if stock_name in stocks:
        quantity = int(input("Enter quantity: "))
        investment = stocks[stock_name] * quantity
        total_investment += investment

        print("Stock:", stock_name)
        print("Investment:", investment)
    else:
        print("Stock not available!")

print("Total Investment:", total_investment)
