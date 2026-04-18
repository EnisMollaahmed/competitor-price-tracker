import json
import urllib.request
from datetime import date


def slugify(title: str) -> str:
    return title.lower().replace(" ", "-")


def fetch_current_prices() -> dict[str, float]:
    url = "https://dummyjson.com/products/category/kitchen-accessories"
    req = urllib.request.Request(url, headers={"User-Agent": "Mozilla/5.0"})
    with urllib.request.urlopen(req) as response:
        data = json.loads(response.read())
    return {slugify(p["title"]): p["price"] for p in data["products"]}


def load_previous_prices(path: str = "database.json") -> dict[str, float]:
    with open(path) as f:
        return json.load(f)


def generate_report(previous: dict, current: dict, output: str = "report.md") -> None:
    changes = []
    for slug, old_price in previous.items():
        new_price = current.get(slug)
        if new_price is None or new_price == old_price:
            continue
        if new_price < old_price:
            changes.append(f"🚨 **{slug}**: ${old_price:.2f} → ${new_price:.2f} (drop of ${old_price - new_price:.2f})")
        else:
            changes.append(f"📈 **{slug}**: ${old_price:.2f} → ${new_price:.2f} (increase of ${new_price - old_price:.2f})")

    lines = [f"# Price Tracker Report", f"**Date:** {date.today()}", ""]
    if changes:
        lines.append("## Price Changes")
        lines.extend(changes)
    else:
        lines.append("No price changes detected today.")

    with open(output, "w") as f:
        f.write("\n".join(lines) + "\n")

    print(f"Report written to {output}")
    for line in changes or ["No price changes detected today."]:
        print(line)


if __name__ == "__main__":
    print("Fetching current prices...")
    current = fetch_current_prices()
    previous = load_previous_prices()
    generate_report(previous, current)
