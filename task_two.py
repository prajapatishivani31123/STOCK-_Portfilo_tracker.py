#reHardcoded stock prices
prices = {"AAPL": 180, "TSLA": 250, "GOOG": 140, "MSFT": 370}

def track_portfolio():
    print("--- Stock Portfolio Tracker ---")
    stock_name = input("Enter stock name (e.g., AAPL): ").upper()
    
    if stock_name in prices:
        try:
            quantity = int(input(f"How many shares of {stock_name} do you own? "))
            total_value = quantity * prices[stock_name]
            
            result = f"Total investment for {quantity} shares of {stock_name}: ${total_value}"
            print(f"\n{result}")
            
            # Optional: Save to .txt file
            with open("portfolio.txt", "a") as f:
                f.write(result + "\n")
            print("Result saved to portfolio.txt.")
            
        except ValueError:
            print("Please enter a valid number for quantity.")
    else:
        print("Stock not found in our database.")

if __name__ == "__main__":
    track_portfolio()