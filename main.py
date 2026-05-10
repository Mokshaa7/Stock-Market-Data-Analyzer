from src.fetch_data import fetch_stock_data
from src.clean_data import clean_stock_data
from src.analysis import analyze_stock
from src.visualization import create_visualizations
from src.report_generator import generate_report

ticker = "AAPL"
start_date = "2023-01-01"
end_date = "2024-01-01"

# Fetch data
df = fetch_stock_data(ticker, start_date, end_date)

# Clean data
df = clean_stock_data(df)

# Analysis
results = analyze_stock(df)

# Visualization
create_visualizations(df)

# Report
generate_report(results)

print("Stock analysis completed successfully.")