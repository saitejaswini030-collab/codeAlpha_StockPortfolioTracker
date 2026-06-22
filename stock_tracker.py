stock_prices = {
    "AAPL": 180,
    "TSLA": 250,
    "GOOGL": 150,
    "MSFT": 400,
    "AMZN": 170
}

stock_name = input("Enter stock name: ").upper()
quantity = int(input("Enter quantity: "))

if stock_name in stock_prices:
    price = stock_prices[stock_name]
    total_investment = price * quantity

    print("\nStock Portfolio Summary")
    print("Stock Name:", stock_name)
    print("Price per Share:", price)
    print("Quantity:", quantity)
    print("Total Investment Value:", total_investment)

    with open("portfolio.txt", "w") as file:
        file.write("Stock Portfolio Summary\n")
        file.write(f"Stock Name: {stock_name}\n")
        file.write(f"Price per Share: {price}\n")
        file.write(f"Quantity: {quantity}\n")
        file.write(f"Total Investment Value: {total_investment}\n")

    print("\nPortfolio saved successfully in portfolio.txt")
else:
    print("Stock not found.")