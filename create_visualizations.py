#!/usr/bin/env python3
"""
Create visualizations for Israel's Unleaded 95 Gasoline Prices
"""

import csv
from datetime import datetime
import matplotlib.pyplot as plt
import matplotlib.dates as mdates

# Read the CSV file
dates = []
prices = []

with open('Unleaded_95_Prices_1990-2024.csv', 'r') as f:
    reader = csv.DictReader(f)
    for row in reader:
        if row['Date'] and row['Unleaded_95_Price']:
            dates.append(datetime.strptime(row['Date'], '%Y-%m-%d'))
            prices.append(float(row['Unleaded_95_Price']))

# Create figure with multiple subplots
fig, axes = plt.subplots(2, 1, figsize=(14, 10))

# Main price chart
ax1 = axes[0]
ax1.plot(dates, prices, linewidth=1.5, color='#2E86AB')
ax1.set_title('Israel Unleaded 95 Gasoline Prices (1990-2024)', fontsize=16, fontweight='bold')
ax1.set_xlabel('Year', fontsize=12)
ax1.set_ylabel('Price (₪)', fontsize=12)
ax1.grid(True, alpha=0.3)
ax1.xaxis.set_major_locator(mdates.YearLocator(5))
ax1.xaxis.set_major_formatter(mdates.DateFormatter('%Y'))

# Highlight notable events
events = [
    (datetime(1991, 1, 17), 'Gulf War', '#FF6B6B'),
    (datetime(2008, 7, 1), '2008 Peak', '#FF6B6B'),
    (datetime(2008, 12, 1), 'Financial Crisis Low', '#4ECDC4'),
    (datetime(2012, 9, 2), 'All-Time High\n₪8.25', '#FF0000'),
    (datetime(2020, 5, 1), 'COVID-19 Low', '#4ECDC4'),
    (datetime(2022, 7, 1), 'Ukraine War Peak', '#FF6B6B'),
]

for date, label, color in events:
    if min(dates) <= date <= max(dates):
        idx = min(range(len(dates)), key=lambda i: abs(dates[i] - date))
        ax1.axvline(x=date, color=color, linestyle='--', alpha=0.5, linewidth=1)
        ax1.annotate(label, xy=(date, prices[idx]), xytext=(10, 10),
                    textcoords='offset points', fontsize=8,
                    bbox=dict(boxstyle='round,pad=0.3', facecolor=color, alpha=0.3))

# Yearly average chart
yearly_data = {}
for date, price in zip(dates, prices):
    year = date.year
    if year not in yearly_data:
        yearly_data[year] = []
    yearly_data[year].append(price)

years = sorted(yearly_data.keys())
yearly_avg = [sum(yearly_data[y])/len(yearly_data[y]) for y in years]

ax2 = axes[1]
bars = ax2.bar(years, yearly_avg, color='#2E86AB', alpha=0.7, edgecolor='black', linewidth=0.5)
ax2.set_title('Average Annual Prices', fontsize=14, fontweight='bold')
ax2.set_xlabel('Year', fontsize=12)
ax2.set_ylabel('Average Price (₪)', fontsize=12)
ax2.grid(True, alpha=0.3, axis='y')
ax2.set_xticks(range(min(years), max(years)+1, 2))
ax2.set_xticklabels(range(min(years), max(years)+1, 2), rotation=45)

# Color code decades
for i, year in enumerate(years):
    if year < 2000:
        bars[i].set_color('#95B8D1')
    elif year < 2010:
        bars[i].set_color('#B8A9C9')
    elif year < 2020:
        bars[i].set_color('#DEEAEE')
    else:
        bars[i].set_color('#C9ADA7')

plt.tight_layout()
plt.savefig('price_analysis.png', dpi=300, bbox_inches='tight')
print("Visualization saved as 'price_analysis.png'")

# Create a decade comparison chart
fig2, ax = plt.subplots(figsize=(10, 6))
decades = {
    '1990s': [p for d, p in zip(dates, prices) if 1990 <= d.year < 2000],
    '2000s': [p for d, p in zip(dates, prices) if 2000 <= d.year < 2010],
    '2010s': [p for d, p in zip(dates, prices) if 2010 <= d.year < 2020],
    '2020s': [p for d, p in zip(dates, prices) if 2020 <= d.year < 2030],
}

bp = ax.boxplot(decades.values(), labels=decades.keys(), patch_artist=True,
                medianprops=dict(color='red', linewidth=2),
                boxprops=dict(facecolor='#2E86AB', alpha=0.7))

ax.set_title('Price Distribution by Decade', fontsize=16, fontweight='bold')
ax.set_ylabel('Price (₪)', fontsize=12)
ax.grid(True, alpha=0.3, axis='y')

plt.tight_layout()
plt.savefig('decade_comparison.png', dpi=300, bbox_inches='tight')
print("Decade comparison saved as 'decade_comparison.png'")
