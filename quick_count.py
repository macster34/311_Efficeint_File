#!/usr/bin/env python3
import json
import sys

def count_cases(filename):
    """Quick count of cases in a GeoJSON file"""
    try:
        with open(filename, 'r') as f:
            data = json.load(f)
            count = len(data.get('features', []))
            print(f"File: {filename}")
            print(f"Total cases: {count}")
            return count
    except Exception as e:
        print(f"Error reading {filename}: {e}")
        return 0

def main():
    files = [
        'summer_2024_311_data.geojson',
        'july_remaining_analysis.geojson'
    ]
    
    print("=== QUICK CASE COUNT ===")
    for file in files:
        count_cases(file)
    
    print("\n=== SUMMARY ===")
    print("Total July reports: 59,133")
    print("Categorized so far: ~46,587")
    print("Remaining for 'Other': ~12,546")

if __name__ == "__main__":
    main() 