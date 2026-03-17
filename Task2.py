def analyze_stock(prices):

    total = 0
    count = 0
    
    for price in prices.values():
        total += price
        count += 1
    
    average = total / count

    results = []

    for date, price in prices.items():
        if price >= average * 1.05 or price <= average * 0.95:
            status = "Volatile"
        else:
            status = "Stable"
        
        results.append((date, status))

    return average, results


stock_prices = {
    "2026-03-10": 100,
    "2026-03-11": 105,
    "2026-03-12": 95,
    "2026-03-13": 120,
    "2026-03-14": 98
}

avg_price, volatility_report = analyze_stock(stock_prices)

print("Average Price:", avg_price)
print("Volatility Report:", volatility_report)