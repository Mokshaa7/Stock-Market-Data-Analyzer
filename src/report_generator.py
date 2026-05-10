def generate_report(results):

    with open("reports/stock_report.txt", "w") as file:

        file.write("STOCK MARKET ANALYSIS REPORT\n")
        file.write("="*40 + "\n")

        for key, value in results.items():
            file.write(f"{key}: {value}\n")