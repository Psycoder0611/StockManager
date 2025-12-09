# Summary: This module contains the user interface and logic for a console-based version of the stock manager program.

from datetime import datetime
from stock_class import Stock, DailyData
from utilities import clear_screen, display_stock_chart
from os import path
import stock_data


# Main Menu
def main_menu(stock_list):
    option = ""
    while option != "0":
        clear_screen()
        print("Stock Analyzer ---")
        print("1 - Manage Stocks (Add, Update, Delete, List)")
        print("2 - Add Daily Stock Data (Date, Price, Volume)")
        print("3 - Show Report")
        print("4 - Show Chart")
        print("5 - Manage Data (Save, Load, Retrieve)")
        print("0 - Exit Program")
        option = input("Enter Menu Option: ")
        while option not in ["1","2","3","4","5","0"]:
            clear_screen()
            print("*** Invalid Option - Try again ***")
            print("Stock Analyzer ---")
            print("1 - Manage Stocks (Add, Update, Delete, List)")
            print("2 - Add Daily Stock Data (Date, Price, Volume)")
            print("3 - Show Report")
            print("4 - Show Chart")
            print("5 - Manage Data (Save, Load, Retrieve)")
            print("0 - Exit Program")
            option = input("Enter Menu Option: ")
        if option == "1":
            manage_stocks(stock_list)
        elif option == "2":
            add_stock_data(stock_list)
        elif option == "3":
            display_report(stock_list)
        elif option == "4":
            display_chart(stock_list)
        elif option == "5":
            manage_data(stock_list)
        else:
            clear_screen()
            print("Goodbye")

# Manage Stocks
def manage_stocks(stock_list):
    option = ""
    while option != "0":
        clear_screen()
        print("Manage Stocks ---")
        print("1 - Add Stock")
        print("2 - Update Shares")
        print("3 - Delete Stock")
        print("4 - List Stocks")
        print("0 - Exit Manage Stocks")
        option = input("Enter Menu Option: ")
        while option not in ["1","2","3","4","0"]:
            clear_screen()
            print("*** Invalid Option - Try again ***")
            print("1 - Add Stock")
            print("2 - Update Shares")
            print("3 - Delete Stock")
            print("4 - List Stocks")
            print("0 - Exit Manage Stocks")
            option = input("Enter Menu Option: ")
        if option == "1":
            add_stock(stock_list)
        elif option == "2":
            update_shares(stock_list)
        elif option == "3":
            delete_stock(stock_list)
        elif option == "4":
            list_stocks(stock_list)
        else:
            print("Returning to Main Menu")

# Add new stock to track
def add_stock(stock_list):
    """
    Add a new stock to the portfolio.
    """
    option = ""
    while option != "0":
        clear_screen()
        print("Add Stock ---")
        print("Enter stock information (or 0 to cancel):")
        
        symbol = input("Stock Symbol: ").upper()
        if symbol == "0":
            break
            
        # Check if stock already exists
        for stock in stock_list:
            if stock.symbol == symbol:
                print(f"\nError: Stock '{symbol}' already exists in portfolio!")
                input("Press Enter to continue...")
                return
        
        name = input("Company Name: ")
        if name == "0":
            break
            
        try:
            shares = float(input("Number of Shares: "))
            if shares < 0:
                print("\nError: Shares cannot be negative!")
                input("Press Enter to continue...")
                continue
        except ValueError:
            print("\nError: Please enter a valid number for shares!")
            input("Press Enter to continue...")
            continue
        
        # Create and add the new stock
        new_stock = Stock(symbol, name, shares)
        stock_list.append(new_stock)
        
        print(f"\nSuccess! Added {shares} shares of {symbol} - {name}")
        
        another = input("\nAdd another stock? (y/n): ").lower()
        if another != 'y':
            break

        
# Buy or Sell Shares Menu
def update_shares(stock_list):
    """
    Menu for buying or selling shares.
    """
    option = ""
    while option != "0":
        clear_screen()
        print("Update Shares ---")
        print("1 - Buy Shares")
        print("2 - Sell Shares")
        print("0 - Return to Manage Stocks Menu")
        option = input("Enter Menu Option: ")
        
        while option not in ["1", "2", "0"]:
            clear_screen()
            print("*** Invalid Option - Try again ***")
            print("Update Shares ---")
            print("1 - Buy Shares")
            print("2 - Sell Shares")
            print("0 - Return to Manage Stocks Menu")
            option = input("Enter Menu Option: ")
        
        if option == "1":
            buy_stock(stock_list)
        elif option == "2":
            sell_stock(stock_list)
        else:
            print("Returning to Manage Stocks Menu")

# Buy Stocks (add to shares)
def buy_stock(stock_list):
    """
    Buy (add) shares to an existing stock.
    """
    clear_screen()
    print("Buy Shares ---")
    
    if len(stock_list) == 0:
        print("No stocks in portfolio!")
        input("Press Enter to continue...")
        return
    
    print("Stock List: [", end="")
    for i, stock in enumerate(stock_list):
        if i > 0:
            print(", ", end="")
        print(stock.symbol, end="")
    print("]")
    
    symbol = input("\nEnter Stock Symbol to buy shares: ").upper()
    
    # Find the stock
    found_stock = None
    for stock in stock_list:
        if stock.symbol == symbol:
            found_stock = stock
            break
    
    if found_stock is None:
        print(f"\nError: Stock '{symbol}' not found in portfolio!")
        input("Press Enter to continue...")
        return
    
    try:
        shares = float(input(f"Enter number of shares to buy for {symbol}: "))
        if shares <= 0:
            print("\nError: Must buy at least 1 share!")
            input("Press Enter to continue...")
            return
        
        found_stock.buy(shares)
        print(f"\nSuccess! Bought {shares} shares of {symbol}")
        print(f"Total shares now: {found_stock.shares}")
        
    except ValueError:
        print("\nError: Please enter a valid number!")
    
    input("\nPress Enter to continue...")



def sell_stock(stock_list):
    """
    Sell (subtract) shares from an existing stock.
    """
    clear_screen()
    print("Sell Shares ---")
    
    if len(stock_list) == 0:
        print("No stocks in portfolio!")
        input("Press Enter to continue...")
        return
    
    print("Stock List: [", end="")
    for i, stock in enumerate(stock_list):
        if i > 0:
            print(", ", end="")
        print(stock.symbol, end="")
    print("]")
    
    symbol = input("\nEnter Stock Symbol to sell shares: ").upper()
    
    # Find the stock
    found_stock = None
    for stock in stock_list:
        if stock.symbol == symbol:
            found_stock = stock
            break
    
    if found_stock is None:
        print(f"\nError: Stock '{symbol}' not found in portfolio!")
        input("Press Enter to continue...")
        return
    
    print(f"Current shares: {found_stock.shares}")
    
    try:
        shares = float(input(f"Enter number of shares to sell for {symbol}: "))
        if shares <= 0:
            print("\nError: Must sell at least 1 share!")
            input("Press Enter to continue...")
            return
        
        if shares > found_stock.shares:
            print(f"\nError: Cannot sell {shares} shares. You only have {found_stock.shares} shares!")
            input("Press Enter to continue...")
            return
        
        found_stock.sell(shares)
        print(f"\nSuccess! Sold {shares} shares of {symbol}")
        print(f"Total shares now: {found_stock.shares}")
        
    except ValueError:
        print("\nError: Please enter a valid number!")
    
    input("\nPress Enter to continue...")


# Remove stock and all daily data
def delete_stock(stock_list):
    """
    Remove a stock and all its historical data from the portfolio.
    """
    clear_screen()
    print("Delete Stock ---")
    
    if len(stock_list) == 0:
        print("No stocks in portfolio!")
        input("Press Enter to continue...")
        return
    
    print("Stock List: [", end="")
    for i, stock in enumerate(stock_list):
        if i > 0:
            print(", ", end="")
        print(stock.symbol, end="")
    print("]")
    
    symbol = input("\nEnter Stock Symbol to delete: ").upper()
    
    # Find the stock
    found_index = -1
    for i, stock in enumerate(stock_list):
        if stock.symbol == symbol:
            found_index = i
            break
    
    if found_index == -1:
        print(f"\nError: Stock '{symbol}' not found in portfolio!")
        input("Press Enter to continue...")
        return
    
    # Confirm deletion
    confirm = input(f"\nAre you sure you want to delete {symbol}? This will remove ALL data! (y/n): ").lower()
    
    if confirm == 'y':
        deleted_stock = stock_list.pop(found_index)
        print(f"\nSuccess! Deleted {deleted_stock.symbol} - {deleted_stock.name}")
    else:
        print("\nDeletion cancelled.")
    
    input("Press Enter to continue...")


# List stocks being tracked
def list_stocks(stock_list):
    """
    Display all stocks in the portfolio.
    """
    clear_screen()
    print("Stock List ---")
    print("=" * 60)
    
    if len(stock_list) == 0:
        print("No stocks in portfolio!")
    else:
        print(f"{'Symbol':<10} {'Company Name':<30} {'Shares':>10}")
        print("-" * 60)
        for stock in stock_list:
            print(f"{stock.symbol:<10} {stock.name:<30} {stock.shares:>10.2f}")
        print("=" * 60)
        print(f"Total stocks: {len(stock_list)}")
    
    input("\nPress Enter to continue...")


# Add Daily Stock Data
def add_stock_data(stock_list):
    """
    Manually add daily price and volume data for a stock.
    """
    clear_screen()
    print("Add Daily Stock Data ---")
    
    if len(stock_list) == 0:
        print("No stocks in portfolio!")
        input("Press Enter to continue...")
        return
    
    print("Stock List: [", end="")
    for i, stock in enumerate(stock_list):
        if i > 0:
            print(", ", end="")
        print(stock.symbol, end="")
    print("]")
    
    symbol = input("\nEnter Stock Symbol: ").upper()
    
    # Find the stock
    found_stock = None
    for stock in stock_list:
        if stock.symbol == symbol:
            found_stock = stock
            break
    
    if found_stock is None:
        print(f"\nError: Stock '{symbol}' not found in portfolio!")
        input("Press Enter to continue...")
        return
    
    # Get date
    date_str = input("Enter date (m/d/yy): ")
    try:
        date_obj = datetime.strptime(date_str, "%m/%d/%y")
    except ValueError:
        print("\nError: Invalid date format! Use m/d/yy (e.g., 1/15/24)")
        input("Press Enter to continue...")
        return
    
    # Get closing price
    try:
        close_price = float(input("Enter closing price: $"))
        if close_price <= 0:
            print("\nError: Price must be positive!")
            input("Press Enter to continue...")
            return
    except ValueError:
        print("\nError: Invalid price!")
        input("Press Enter to continue...")
        return
    
    # Get volume
    try:
        volume = float(input("Enter volume: "))
        if volume < 0:
            print("\nError: Volume cannot be negative!")
            input("Press Enter to continue...")
            return
    except ValueError:
        print("\nError: Invalid volume!")
        input("Press Enter to continue...")
        return
    
    # Create and add daily data
    daily_data = DailyData(date_obj, close_price, volume)
    found_stock.add_data(daily_data)
    
    print(f"\nSuccess! Added data for {symbol} on {date_str}")
    print(f"Price: ${close_price:,.2f}, Volume: {volume:,.0f}")
    
    input("\nPress Enter to continue...")



# Display Report for All Stocks
def display_report(stock_list):
    """
    Display a detailed report of all stocks and their historical data.
    """
    clear_screen()
    print("Stock Report ---")
    print("=" * 80)
    
    if len(stock_list) == 0:
        print("No stocks in portfolio!")
        input("\nPress Enter to continue...")
        return
    
    for stock in stock_list:
        print(f"\n{stock.symbol} - {stock.name}")
        print(f"Shares: {stock.shares:,.2f}")
        print("-" * 80)
        
        if len(stock.DataList) == 0:
            print("  No historical data available.")
        else:
            print(f"{'Date':<12} {'Close Price':>15} {'Volume':>20}")
            print("-" * 80)
            
            # Sort data by date (oldest first)
            sorted_data = sorted(stock.DataList, key=lambda x: x.date)
            
            for daily_data in sorted_data:
                date_str = daily_data.date.strftime("%m/%d/%y")
                print(f"{date_str:<12} ${daily_data.close:>14,.2f} {daily_data.volume:>20,.0f}")
            
            # Calculate some statistics
            if len(sorted_data) > 0:
                first_price = sorted_data[0].close
                last_price = sorted_data[-1].close
                change = last_price - first_price
                percent_change = (change / first_price) * 100 if first_price != 0 else 0
                
                print("-" * 80)
                print(f"First Price: ${first_price:,.2f} | Last Price: ${last_price:,.2f}")
                print(f"Change: ${change:,.2f} ({percent_change:+.2f}%)")
                print(f"Total Data Points: {len(sorted_data)}")
        
        print("=" * 80)
    
    input("\nPress Enter to continue...")

  


# Display Chart
def display_chart(stock_list):
    """
    Display a price chart for a selected stock.
    """
    clear_screen()
    print("Display Chart ---")
    
    if len(stock_list) == 0:
        print("No stocks in portfolio!")
        input("Press Enter to continue...")
        return
    
    print("Stock List: [", end="")
    for i, stock in enumerate(stock_list):
        if i > 0:
            print(", ", end="")
        print(stock.symbol, end="")
    print("]")
    
    symbol = input("\nEnter Stock Symbol to chart: ").upper()
    
    # Find the stock
    found_stock = None
    for stock in stock_list:
        if stock.symbol == symbol:
            found_stock = stock
            break
    
    if found_stock is None:
        print(f"\nError: Stock '{symbol}' not found in portfolio!")
        input("Press Enter to continue...")
        return
    
    if len(found_stock.DataList) == 0:
        print(f"\nError: No historical data available for {symbol}!")
        input("Press Enter to continue...")
        return
    
    # Call the utility function to display the chart
    print(f"\nGenerating chart for {symbol}...")
    display_stock_chart(stock_list, symbol)
    
    input("\nPress Enter to continue...")

# Manage Data Menu
def manage_data(stock_list):
    option = ""
    while option != "0":
        clear_screen()
        print("Manage Data ---")
        print("1 - Save Data to Database")
        print("2 - Load Data from Database")
        print("3 - Retrieve Data from Web")
        print("4 - Import from CSV File")
        print("0 - Return to Main Menu")
        option = input("Enter Menu Option: ")
        
        while option not in ["1", "2", "3", "4", "0"]:
            clear_screen()
            print("*** Invalid Option - Try again ***")
            print("Manage Data ---")
            print("1 - Save Data to Database")
            print("2 - Load Data from Database")
            print("3 - Retrieve Data from Web")
            print("4 - Import from CSV File")
            print("0 - Return to Main Menu")
            option = input("Enter Menu Option: ")
        
        if option == "1":
            stock_data.save_stock_data(stock_list)
            print("Data Saved!")
            input("Press Enter to continue...")
            
        elif option == "2":
            stock_data.load_stock_data(stock_list)
            print("Data Loaded!")
            input("Press Enter to continue...")
            
        elif option == "3":
            retrieve_from_web(stock_list)
            
        elif option == "4":
            import_csv(stock_list)
            
        else:
            print("Returning to Main Menu")

# Get stock price and volume history from Yahoo! Finance using Web Scraping
def retrieve_from_web(stock_list):
    clear_screen()
    print("Retrieve Data from Web ---")
    
    dateFrom = input("Enter Starting Date (m/d/yy): ")
    dateTo = input("Enter Ending Date (m/d/yy): ")
    
    try:
        recordCount = stock_data.retrieve_stock_web(dateFrom, dateTo, stock_list)
        print(f"\n{recordCount} records retrieved successfully!")
        print("Data has been added to your stocks.")
        
    except Exception as e:
        print(f"\nError retrieving data from web: {e}")
        print("Please check:")
        print("1. Chrome Driver is installed and in your PATH")
        print("2. Your internet connection is working")
        print("3. The stock symbols are valid")
        print("4. The date format is correct (m/d/yy)")
    
    input("\nPress Enter to continue...")

# Import stock price and volume history from Yahoo! Finance using CSV Import

def import_csv(stock_list):
    clear_screen()
    print("Import CSV File ---")
    
    print("\nStocks in portfolio:")
    for stock in stock_list:
        print(f"  {stock.symbol} - {stock.name}")
    
    symbol = input("\nEnter Stock Symbol to import data for: ").upper()
    
    stock_found = False
    for stock in stock_list:
        if stock.symbol == symbol:
            stock_found = True
            break
    
    if not stock_found:
        print(f"\nError: Stock '{symbol}' not found in portfolio.")
        print("Please add the stock first before importing data.")
        input("\nPress Enter to continue...")
        return
    
    filename = input("Enter full path to CSV file: ")
    
    try:
        stock_data.import_stock_web_csv(stock_list, symbol, filename)
        print(f"\nSuccess! Data imported for {symbol}")
        print("You can view the data in the Stock Report.")
        
    except FileNotFoundError:
        print(f"\nError: File '{filename}' not found.")
        print("Please check the path and try again.")
        
    except Exception as e:
        print(f"\nError importing CSV: {e}")
        print("Please ensure:")
        print("1. The file is a valid Yahoo Finance CSV")
        print("2. The file path is correct")
        print("3. The file is not open in another program")
    
    input("\nPress Enter to continue...")

# Begin program
def main():
    #check for database, create if not exists
    if path.exists("stocks.db") == False:
        stock_data.create_database()
    stock_list = []
    main_menu(stock_list)

# Program Starts Here
if __name__ == "__main__":
    # execute only if run as a stand-alone script
    main()