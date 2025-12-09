#Helper Functions

import matplotlib.pyplot as plt

from os import system, name

# Function to Clear the Screen
def clear_screen():
    if name == "nt": # User is running Windows
        _ = system('cls')
    else: # User is running Linux or Mac
        _ = system('clear')

# Function to sort the stock list (alphabetical)
def sortStocks(stock_list):
    ## Sort the stock list
    stock_list.sort(key=lambda stock: stock.symbol)


# Function to sort the daily stock data (oldest to newest) for all stocks
def sortDailyData(stock_list):
    for stock in stock_list:
        stock.DataList.sort(key=lambda daily_data: daily_data.date)


# Function to create stock chart
def display_stock_chart(stock_list,symbol):
    # Find the stock with the matching symbol
    found_stock = None
    for stock in stock_list:
        if stock.symbol == symbol:
            found_stock = stock
            break
    
    # Check if stock was found
    if found_stock is None:
        print(f"Error: Stock '{symbol}' not found in portfolio!")
        return
    
    # Check if there's data to chart
    if len(found_stock.DataList) == 0:
        print(f"Error: No historical data available for {symbol}!")
        return
    
    # Sort data by date (oldest to newest)
    sorted_data = sorted(found_stock.DataList, key=lambda x: x.date)
    
    # Extract dates and closing prices
    dates = [daily_data.date for daily_data in sorted_data]
    prices = [daily_data.close for daily_data in sorted_data]
    
    # Create the chart
    plt.figure(figsize=(12, 6))
    
    # Plot the line chart
    plt.plot(dates, prices, marker='o', linestyle='-', linewidth=2, 
             markersize=4, color='#2E86AB', label='Close Price')
    
    # Customize the chart
    plt.title(f'{found_stock.symbol} - {found_stock.name} Stock Price History', 
              fontsize=16, fontweight='bold', pad=20)
    plt.xlabel('Date', fontsize=12, fontweight='bold')
    plt.ylabel('Price ($)', fontsize=12, fontweight='bold')
    
    # Format y-axis to show currency
    ax = plt.gca()
    ax.yaxis.set_major_formatter(plt.FuncFormatter(lambda x, p: f'${x:,.2f}'))
    
    # Rotate x-axis labels for better readability
    plt.xticks(rotation=45, ha='right')
    
    # Add grid for easier reading
    plt.grid(True, alpha=0.3, linestyle='--')
    
    # Add legend
    plt.legend(loc='best', fontsize=10)
    
    # Tight layout to prevent label cutoff
    plt.tight_layout()
    
    # Display the chart
    plt.show()
