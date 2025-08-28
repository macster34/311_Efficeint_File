#!/usr/bin/env python3
import json

def main():
    print("=== DETAILED CATEGORY TALLY ===")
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
    
    print("DETAILED BREAKDOWN:")
    print("=" * 50)
    
    for category, count in categories.items():
        percentage = (count / total_july) * 100
        print(f"{category:25} {count:6,} cases ({percentage:5.1f}%)")
    
    print("=" * 50)
    print(f"{'TOTAL CATEGORIZED':25} {total_categorized:6,} cases ({(total_categorized/total_july)*100:5.1f}%)")
    print(f"{'REMAINING FOR OTHER':25} {total_july - total_categorized:6,} cases ({((total_july - total_categorized)/total_july)*100:5.1f}%)")
    print(f"{'TOTAL JULY REPORTS':25} {total_july:6,} cases (100.0%)")
    
    print()
    print("CATEGORY RANKINGS:")
    print("=" * 30)
    sorted_categories = sorted(categories.items(), key=lambda x: x[1], reverse=True)
    for i, (category, count) in enumerate(sorted_categories, 1):
        percentage = (count / total_july) * 100
        print(f"{i}. {category:20} {count:6,} cases ({percentage:5.1f}%)")
    
    print()
    print("HURRICANE BERYL IMPACT CATEGORIES:")
    print("=" * 40)
    hurricane_categories = {
        "Storm Debris": 8802,
        "Power Outage": 1286,
        "Flood & Drainage": 8436
    }
    hurricane_total = sum(hurricane_categories.values())
    hurricane_percentage = (hurricane_total / total_july) * 100
    
    for category, count in hurricane_categories.items():
        percentage = (count / total_july) * 100
        print(f"  {category:20} {count:6,} cases ({percentage:5.1f}%)")
    print(f"  {'TOTAL HURRICANE IMPACT':20} {hurricane_total:6,} cases ({hurricane_percentage:5.1f}%)")

if __name__ == "__main__":
    main() 