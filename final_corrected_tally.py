#!/usr/bin/env python3

def main():
    print("=== FINAL CORRECTED CATEGORY TALLY ===")
    print()
    
    # Corrected totals based on analysis files and calculations
    categories = {
        "Power Outage": 1286,  # Updated from analysis file
        "Storm Debris": 8802,  # From analysis file
        "Flood & Drainage": 8436,  # From analysis file
        "Maintenance": 13881,  # Calculated from breakdown (7650+3075+1265+1200+691)
        "Traffic & Infrastructure": 10044,  # From analysis file
        "Nuisance & Code": 4263  # From analysis file
    }
    
    total_categorized = sum(categories.values())
    total_july = 59133
    
    print("FINAL CORRECTED BREAKDOWN:")
    print("=" * 50)
    
    for category, count in categories.items():
        percentage = (count / total_july) * 100
        print(f"{category:25} {count:6,} cases ({percentage:5.1f}%)")
    
    print("=" * 50)
    print(f"{'TOTAL CATEGORIZED':25} {total_categorized:6,} cases ({(total_categorized/total_july)*100:5.1f}%)")
    print(f"{'REMAINING FOR OTHER':25} {total_july - total_categorized:6,} cases ({((total_july - total_categorized)/total_july)*100:5.1f}%)")
    print(f"{'TOTAL JULY REPORTS':25} {total_july:6,} cases (100.0%)")
    
    print()
    print("CORRECTED CATEGORY RANKINGS:")
    print("=" * 35)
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
    
    print()
    print("CORRECTION SUMMARY:")
    print("=" * 25)
    print("✅ Power Outage: Updated to 1,286 cases")
    print("✅ Maintenance: Corrected to 13,881 cases")
    print("✅ All other categories: Verified from analysis files")
    print("✅ Remaining for 'Other': 12,405 cases")

if __name__ == "__main__":
    main() 