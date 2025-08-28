#!/usr/bin/env python3
import json

def main():
    print("=== CATEGORY TALLY ===")
    print()
    
    # Our categorized totals from analysis files
    categories = {
        "Power Outage": 1286,  # 1170 + 116
        "Storm Debris": 8802,
        "Flood & Drainage": 8436,
        "Maintenance": 13872,
        "Traffic & Infrastructure": 10044,
        "Nuisance & Code": 4263
    }
    
    total_categorized = sum(categories.values())
    total_july = 59133
    
    print("CATEGORIZED CASES:")
    for category, count in categories.items():
        print(f"  {category}: {count:,} cases")
    
    print()
    print(f"TOTAL CATEGORIZED: {total_categorized:,} cases")
    print(f"TOTAL JULY REPORTS: {total_july:,} cases")
    print(f"REMAINING FOR 'OTHER': {total_july - total_categorized:,} cases")
    print()
    
    # Check what's actually in july_remaining_analysis.geojson
    try:
        with open('july_remaining_analysis.geojson', 'r') as f:
            data = json.load(f)
            actual_remaining = len(data.get('features', []))
            print(f"ACTUAL CASES IN july_remaining_analysis.geojson: {actual_remaining:,}")
            print()
            
            if actual_remaining != (total_july - total_categorized):
                print("⚠️  DISCREPANCY FOUND!")
                print(f"Expected remaining: {total_july - total_categorized:,}")
                print(f"Actual remaining: {actual_remaining:,}")
                print(f"Difference: {actual_remaining - (total_july - total_categorized):,}")
    except Exception as e:
        print(f"Error reading july_remaining_analysis.geojson: {e}")

if __name__ == "__main__":
    main() 