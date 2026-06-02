"""
Stock Portfolio Tracker
Calculates total investment based on manually defined stock prices.
"""
import os
stock_prices = {
    "AAPL": 180,
    "TSLA": 250,
    "GOOGL": 140,
    "MSFT": 380,
    "AMZN": 170
}

def display_available_stocks():
    """Display all available stocks and their prices."""
    print("\n" + "="*50)
    print("Available Stocks and Prices:")
    print("="*50)
    for stock, price in stock_prices.items():
        print(f"{stock:8} : ${price:>6.2f}")
    print("="*50 + "\n")
    
def calculate_portfolio():
    """Calculate portfolio value based on user inputs."""
    portfolio = {}
    total_investment = 0
    display_available_stocks()
    
    print("Enter your stocks (type 'done' to finish)")
    print("-" * 50)
    
    while True:
        stock_name = input("\nEnter stock name (or 'done' to finish): ").upper().strip()
        if stock_name == "DONE":
            if not portfolio:
                print("No stocks added. Exiting...")
                return None
            break
        if stock_name not in stock_prices:
            print(f"❌ '{stock_name}' not found. Available stocks: {', '.join(stock_prices.keys())}")
            continue
        try:
            quantity = float(input(f"Enter quantity for {stock_name}: "))
            if quantity < 0:
                print("❌ Quantity cannot be negative!")
                continue
            if quantity == 0:
                print("❌ Quantity must be greater than 0!")
                continue
        except ValueError:
            print("❌ Invalid input! Please enter a valid number.")
            continue
        if stock_name in portfolio:
            portfolio[stock_name] += quantity
        else:
            portfolio[stock_name] = quantity
        
        investment = quantity * stock_prices[stock_name]
        total_investment += investment
        print(f"✓ Added: {quantity} shares of {stock_name} @ ${stock_prices[stock_name]} = ${investment:.2f}")
    
    return portfolio, total_investment

def display_summary(portfolio, total_investment):
    """Display portfolio summary."""
    print("\n" + "="*50)
    print("PORTFOLIO SUMMARY")
    print("="*50)
    print(f"{'Stock':<10} {'Quantity':<12} {'Price':<12} {'Total':<12}")
    print("-"*50)
    
    for stock, quantity in portfolio.items():
        price = stock_prices[stock]
        total = quantity * price
        print(f"{stock:<10} {quantity:<12.2f} ${price:<11.2f} ${total:<11.2f}")
    
    print("-"*50)
    print(f"{'TOTAL INVESTMENT VALUE':<34} ${total_investment:.2f}")
    print("="*50 + "\n")

def save_results(portfolio, total_investment):
    """Save portfolio results to file (optional)."""
    while True:
        save_choice = input("Do you want to save the results? (yes/no): ").lower().strip()
        
        if save_choice in ["yes", "y"]:
            file_type = input("Choose format (txt/csv): ").lower().strip()
            
            if file_type == "txt":
                save_to_txt(portfolio, total_investment)
            elif file_type == "csv":
                save_to_csv(portfolio, total_investment)
            else:
                print("❌ Invalid format! Please choose 'txt' or 'csv'.")
                continue
            break
        elif save_choice in ["no", "n"]:
            print("Results not saved.")
            break
        else:
            print("❌ Invalid input! Please enter 'yes' or 'no'.")

def save_to_txt(portfolio, total_investment):
    """Save portfolio to .txt file."""
    try:
        filename = "portfolio_results.txt"
        new_file = not os.path.exists(filename)
        with open(filename, "a") as file:
            if new_file:
                file.write("=" * 60 + "\n")
                file.write("STOCK PORTFOLIO TRACKER - RESULTS\n")
                file.write("=" * 60 + "\n\n")
            else:
                file.write("\n" + "=" * 60 + "\n")
                file.write("NEW RUN - ADDING RESULTS\n")
                file.write("=" * 60 + "\n\n")

            file.write(f"{'Stock':<12} | {'Quantity':<15} | {'Price':<15} | {'Total':<15}\n")
            file.write("-" * 60 + "\n")

            for stock, quantity in portfolio.items():
                price = stock_prices[stock]
                total = quantity * price
                file.write(f"{stock:<12} | {quantity:>14.2f} | ${price:>13.2f} | ${total:>13.2f}\n")

            file.write("-" * 60 + "\n")
            file.write(f"{'TOTAL INVESTMENT':<12} | {'':<15} | {'':<15} | ${total_investment:>13.2f}\n")
            file.write("=" * 60 + "\n")

        print(f"✓ Results appended to '{filename}'")
    except Exception as e:
        print(f"❌ Error saving file: {e}")

def save_to_csv(portfolio, total_investment):
    """Save portfolio to .csv file."""
    try:
        filename = "portfolio_results.csv"
        new_file = not os.path.exists(filename)
        with open(filename, "a") as file:
            if new_file:
                file.write("=" * 60 + "\n")
                file.write("STOCK PORTFOLIO TRACKER - RESULTS\n")
                file.write("=" * 60 + "\n\n")
            else:
                file.write("\n" + "=" * 60 + "\n")
                file.write("NEW RUN - ADDING RESULTS\n")
                file.write("=" * 60 + "\n\n")

            file.write(f"{'Stock':<12} | {'Quantity':<15} | {'Price':<15} | {'Total':<15}\n")
            file.write("-" * 60 + "\n")

            for stock, quantity in portfolio.items():
                price = stock_prices[stock]
                total = quantity * price
                file.write(f"{stock:<12} | {quantity:>14.2f} | ${price:>13.2f} | ${total:>13.2f}\n")

            file.write("-" * 60 + "\n")
            file.write(f"{'TOTAL INVESTMENT':<12} | {'':<15} | {'':<15} | ${total_investment:>13.2f}\n")
            file.write("=" * 60 + "\n")

        print(f"✓ Results appended to '{filename}'")
    except Exception as e:
        print(f"❌ Error saving file: {e}")

def main():
    """Main program flow."""
    print("\n" + "="*50)
    print("WELCOME TO STOCK PORTFOLIO TRACKER")
    print("="*50)
    
    result = calculate_portfolio()
    
    if result:
        portfolio, total_investment = result
        display_summary(portfolio, total_investment)
        save_results(portfolio, total_investment)
    
    print("Thank you for using Stock Portfolio Tracker!")

if __name__ == "__main__":
    main()
