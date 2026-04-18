# Competitor Price Tracker

A lightweight Python automation tool that monitors competitor product prices daily and generates a clean markdown report highlighting any price changes.

---

## What It Does

The script fetches live product prices from a competitor's catalog, compares them against your previously recorded prices, and produces a report that flags:

- 🚨 **Price drops** — the competitor lowered their price
- 📈 **Price increases** — the competitor raised their price
- **No change** — silently ignored to keep the report clean

If no prices changed, the report simply states: *"No price changes detected today."*

---

## How It Works

```
database.json  ──►  tracker.py  ──►  report.md
(your prices)       (compares)       (the output)
                        │
                 live API fetch
                (competitor site)
```

1. **`database.json`** stores the product slugs and the last known prices you care about tracking.
2. **`tracker.py`** fetches the current prices from the competitor's product API.
3. It compares each product's current price against your stored price.
4. It writes the results to **`report.md`** with the date and a clear summary of what changed.

---

## Project Structure

```
Project1/
├── tracker.py       # Main script
├── database.json    # Your tracked products and their last known prices
└── report.md        # Auto-generated daily report (output)
```

---

## Example

**`database.json`**
```json
{
    "bamboo-spatula": 4.00,
    "pan": 30.00,
    "knife": 14.99
}
```

**Generated `report.md`**
```
# Price Tracker Report
**Date:** 2026-04-18

## Price Changes
📈 **bamboo-spatula**: $4.00 → $7.99 (increase of $3.99)
🚨 **pan**: $30.00 → $24.99 (drop of $5.01)
```

---

## How to Use

**1. Add the products you want to track in `database.json`:**
```json
{
    "product-slug": 19.99,
    "another-product": 49.00
}
```
Product slugs are the product name in lowercase with spaces replaced by hyphens (e.g. `"Bamboo Spatula"` → `"bamboo-spatula"`).

**2. Run the tracker:**
```bash
python3 tracker.py
```

**3. Open `report.md` to see the results.**

---

## Requirements

- Python 3.x (no third-party libraries required — uses the standard library only)

---

## Customization

| What you want to change | Where to change it |
|---|---|
| Products to track | `database.json` |
| Price data source (API URL) | `fetch_current_prices()` in `tracker.py` |
| Report format | `generate_report()` in `tracker.py` |

---

## Use Case

This tool is ideal for e-commerce businesses and freelancers who need to:
- Monitor competitor pricing without manual checking
- Keep a dated history of price changes
- Automate reporting as part of a larger business intelligence workflow
