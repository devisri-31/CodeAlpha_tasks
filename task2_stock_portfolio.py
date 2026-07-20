
stock_prices = {
    "AAPL": 180,
    "TSLA": 250,
    "GOOGL": 140,
    "MSFT": 420,
    "AMZN": 185,
}


def get_portfolio():
    """Ask the user for stocks and quantities. Returns a dict {stock: qty}."""
    portfolio = {}

    print("Available stocks and prices:")
    for name, price in stock_prices.items():
        print(f"  {name}: ${price}")
    print("\nEnter your stocks (type 'done' when finished).\n")

    while True:
        name = input("Stock symbol: ").upper().strip()

        if name == "DONE":
            break

        if name not in stock_prices:
            print("⚠  Unknown stock. Please pick one from the list above.\n")
            continue

        quantity_input = input(f"Quantity of {name}: ").strip()

        
        if not quantity_input.isdigit():
            print("⚠  Please enter a whole number for quantity.\n")
            continue

        quantity = int(quantity_input)

        
        portfolio[name] = portfolio.get(name, 0) + quantity
        print(f"✅ Added {quantity} share(s) of {name}.\n")

    return portfolio


def calculate_total(portfolio):
    """Calculate the total investment value of the portfolio."""
    total = 0
    for name, quantity in portfolio.items():
        total += stock_prices[name] * quantity
    return total


def save_results(portfolio, total):
    """Optionally save the portfolio summary to a .txt or .csv file."""
    choice = input("Save results to a file? (txt/csv/no): ").lower().strip()

    if choice == "txt":
        with open("portfolio.txt", "w") as f:
            f.write("My Stock Portfolio\n")
            f.write("==================\n")
            for name, quantity in portfolio.items():
                value = stock_prices[name] * quantity
                f.write(f"{name}: {quantity} share(s) x ${stock_prices[name]} = ${value}\n")
            f.write(f"\nTotal investment: ${total}\n")
        print("💾 Saved to portfolio.txt")

    elif choice == "csv":
        with open("portfolio.csv", "w") as f:
            f.write("Stock,Quantity,Price,Value\n")
            for name, quantity in portfolio.items():
                value = stock_prices[name] * quantity
                f.write(f"{name},{quantity},{stock_prices[name]},{value}\n")
            f.write(f"Total,,,{total}\n")
        print("💾 Saved to portfolio.csv")

    else:
        print("Results not saved.")


def main():
    print("=" * 40)
    print("     STOCK PORTFOLIO TRACKER")
    print("=" * 40 + "\n")

    portfolio = get_portfolio()

    if not portfolio:
        print("\nNo stocks entered. Goodbye!")
        return

    total = calculate_total(portfolio)

    print("\n--- Portfolio Summary ---")
    for name, quantity in portfolio.items():
        value = stock_prices[name] * quantity
        print(f"{name}: {quantity} x ${stock_prices[name]} = ${value}")

    print(f"\n💰 Total investment value: ${total}\n")

    save_results(portfolio, total)


if __name__ == "__main__":
    main()
