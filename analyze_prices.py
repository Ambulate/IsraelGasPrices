#!/usr/bin/env python3
"""
Analysis of Israel's Unleaded 95 Gasoline Prices (1990-2024)
"""

import csv
from datetime import datetime
from collections import defaultdict
import statistics

# Read the CSV file
prices = []
with open('Unleaded_95_Prices_1990-2024.csv', 'r') as f:
    reader = csv.DictReader(f)
    for row in reader:
        if row['Date'] and row['Unleaded_95_Price']:  # Skip empty rows
            date = datetime.strptime(row['Date'], '%Y-%m-%d')
            price = float(row['Unleaded_95_Price'])
            prices.append({'date': date, 'price': price})

# Basic Statistics
all_prices = [p['price'] for p in prices]
print("=" * 70)
print("ISRAEL UNLEADED 95 GASOLINE PRICE ANALYSIS (1990-2024)")
print("=" * 70)
print()

print("OVERALL STATISTICS")
print("-" * 70)
print(f"Total data points: {len(prices)}")
print(f"Date range: {prices[0]['date'].strftime('%Y-%m-%d')} to {prices[-1]['date'].strftime('%Y-%m-%d')}")
print(f"Average price: ₪{statistics.mean(all_prices):.2f}")
print(f"Median price: ₪{statistics.median(all_prices):.2f}")
print(f"Minimum price: ₪{min(all_prices):.2f}")
print(f"Maximum price: ₪{max(all_prices):.2f}")
print(f"Standard deviation: ₪{statistics.stdev(all_prices):.2f}")
print(f"Price range: ₪{max(all_prices) - min(all_prices):.2f}")
print()

# Find extremes
min_entry = min(prices, key=lambda x: x['price'])
max_entry = max(prices, key=lambda x: x['price'])
print("PRICE EXTREMES")
print("-" * 70)
print(f"Lowest price: ₪{min_entry['price']:.2f} on {min_entry['date'].strftime('%Y-%m-%d')}")
print(f"Highest price: ₪{max_entry['price']:.2f} on {max_entry['date'].strftime('%Y-%m-%d')}")
print(f"Price increase: {((max_entry['price'] - min_entry['price']) / min_entry['price'] * 100):.1f}% from min to max")
print()

# Decade analysis
decades = defaultdict(list)
for p in prices:
    decade = (p['date'].year // 10) * 10
    decades[decade].append(p['price'])

print("DECADE-BY-DECADE ANALYSIS")
print("-" * 70)
for decade in sorted(decades.keys()):
    avg = statistics.mean(decades[decade])
    print(f"{decade}s: Avg ₪{avg:.2f}, Min ₪{min(decades[decade]):.2f}, Max ₪{max(decades[decade]):.2f}")
print()

# Year-by-year analysis
years = defaultdict(list)
for p in prices:
    years[p['date'].year].append(p['price'])

print("YEARLY AVERAGE PRICES")
print("-" * 70)
for year in sorted(years.keys()):
    avg = statistics.mean(years[year])
    print(f"{year}: ₪{avg:.2f}")
print()

# Biggest single price changes
changes = []
for i in range(1, len(prices)):
    change = prices[i]['price'] - prices[i-1]['price']
    pct_change = (change / prices[i-1]['price']) * 100
    changes.append({
        'from_date': prices[i-1]['date'],
        'to_date': prices[i]['date'],
        'from_price': prices[i-1]['price'],
        'to_price': prices[i]['price'],
        'change': change,
        'pct_change': pct_change
    })

print("TOP 10 LARGEST PRICE INCREASES")
print("-" * 70)
largest_increases = sorted(changes, key=lambda x: x['change'], reverse=True)[:10]
for i, change in enumerate(largest_increases, 1):
    print(f"{i}. {change['from_date'].strftime('%Y-%m-%d')} to {change['to_date'].strftime('%Y-%m-%d')}: "
          f"₪{change['from_price']:.2f} → ₪{change['to_price']:.2f} "
          f"(+₪{change['change']:.2f}, +{change['pct_change']:.1f}%)")
print()

print("TOP 10 LARGEST PRICE DECREASES")
print("-" * 70)
largest_decreases = sorted(changes, key=lambda x: x['change'])[:10]
for i, change in enumerate(largest_decreases, 1):
    print(f"{i}. {change['from_date'].strftime('%Y-%m-%d')} to {change['to_date'].strftime('%Y-%m-%d')}: "
          f"₪{change['from_price']:.2f} → ₪{change['to_price']:.2f} "
          f"(₪{change['change']:.2f}, {change['pct_change']:.1f}%)")
print()

# Overall trend
start_price = prices[0]['price']
end_price = prices[-1]['price']
total_change = end_price - start_price
total_pct_change = (total_change / start_price) * 100
years_elapsed = (prices[-1]['date'] - prices[0]['date']).days / 365.25

print("OVERALL TREND")
print("-" * 70)
print(f"Starting price ({prices[0]['date'].strftime('%Y-%m-%d')}): ₪{start_price:.2f}")
print(f"Ending price ({prices[-1]['date'].strftime('%Y-%m-%d')}): ₪{end_price:.2f}")
print(f"Total change: +₪{total_change:.2f} (+{total_pct_change:.1f}%)")
print(f"Average annual increase: ₪{total_change/years_elapsed:.2f}/year ({total_pct_change/years_elapsed:.1f}%/year)")
print()

# Notable periods
print("NOTABLE PERIODS")
print("-" * 70)

# COVID-19 crash (2020)
covid_period = [p for p in prices if p['date'].year == 2020]
if covid_period:
    pre_covid = max([p for p in prices if p['date'].year == 2019 and p['date'].month == 12], key=lambda x: x['date'])
    covid_low = min(covid_period, key=lambda x: x['price'])
    print(f"COVID-19 Impact (2020):")
    print(f"  Pre-COVID (Dec 2019): ₪{pre_covid['price']:.2f}")
    print(f"  Lowest in 2020: ₪{covid_low['price']:.2f} on {covid_low['date'].strftime('%Y-%m-%d')}")
    print(f"  Drop: ₪{pre_covid['price'] - covid_low['price']:.2f} ({((pre_covid['price'] - covid_low['price']) / pre_covid['price'] * 100):.1f}%)")
    print()

# 2008 Financial Crisis
crisis_period = [p for p in prices if p['date'].year == 2008]
if crisis_period:
    crisis_high = max(crisis_period, key=lambda x: x['price'])
    crisis_low = min(crisis_period, key=lambda x: x['price'])
    print(f"2008 Financial Crisis:")
    print(f"  Peak: ₪{crisis_high['price']:.2f} on {crisis_high['date'].strftime('%Y-%m-%d')}")
    print(f"  Low: ₪{crisis_low['price']:.2f} on {crisis_low['date'].strftime('%Y-%m-%d')}")
    print(f"  Swing: ₪{crisis_high['price'] - crisis_low['price']:.2f} ({((crisis_high['price'] - crisis_low['price']) / crisis_low['price'] * 100):.1f}%)")
    print()

# 2022 spike (Ukraine war)
ukraine_period = [p for p in prices if p['date'].year == 2022]
if ukraine_period:
    ukraine_high = max(ukraine_period, key=lambda x: x['price'])
    pre_ukraine = max([p for p in prices if p['date'].year == 2021 and p['date'].month == 12], key=lambda x: x['date'])
    print(f"2022 Price Spike (Ukraine War):")
    print(f"  Pre-war (Dec 2021): ₪{pre_ukraine['price']:.2f}")
    print(f"  Peak in 2022: ₪{ukraine_high['price']:.2f} on {ukraine_high['date'].strftime('%Y-%m-%d')}")
    print(f"  Increase: ₪{ukraine_high['price'] - pre_ukraine['price']:.2f} ({((ukraine_high['price'] - pre_ukraine['price']) / pre_ukraine['price'] * 100):.1f}%)")
    print()

print("=" * 70)
