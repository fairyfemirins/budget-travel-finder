#!/usr/bin/env python3
import argparse
import json
from datetime import datetime

# Mock data for MVP
MOCK_DESTINATIONS = {
    "2026-06-01": {
        "500": ["Mexico City", "Bogotá", "Lisbon"],
        "1000": ["Tokyo", "Istanbul", "Bangkok"],
        "1500": ["Sydney", "Cape Town", "New York"]
    }
}

def find_destinations(date, budget):
    """Find destinations for a given date and budget."""
    date_str = date.strftime("%Y-%m-%d")
    return MOCK_DESTINATIONS.get(date_str, {}).get(str(budget), [])

def main():
    parser = argparse.ArgumentParser(description="Find travel destinations within your budget.")
    parser.add_argument("--date", type=str, required=True, help="Travel date (YYYY-MM-DD)")
    parser.add_argument("--budget", type=int, required=True, help="Budget for the ticket (USD)")
    args = parser.parse_args()

    try:
        date = datetime.strptime(args.date, "%Y-%m-%d")
    except ValueError:
        print("Error: Invalid date format. Use YYYY-MM-DD.")
        return

    destinations = find_destinations(date, args.budget)
    if destinations:
        print(f"Destinations you can visit on {args.date} for ${args.budget}:")
        for dest in destinations:
            print(f"- {dest}")
    else:
        print("No destinations found for your budget and date.")

if __name__ == "__main__":
    main()