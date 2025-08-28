#!/usr/bin/env python3

def main():
    print("=== MAINTENANCE DISCREPANCY CHECK ===")
    print()
    
    # From july_2024_maintenance_analysis.txt
    categories = {
        "Missed Pickup Services": 7650,
        "Container Issues": 3075,
        "Recycling Services": 1265,
        "SWM Escalation": 1200,
        "Storm-Related Maintenance": 691
    }
    
    calculated_total = sum(categories.values())
    our_tally = 13872
    file_total = 13872  # From line 152 of analysis file
    
    print("BREAKDOWN FROM ANALYSIS FILE:")
    for category, count in categories.items():
        print(f"  {category}: {count:,} cases")
    
    print()
    print(f"Calculated total: {calculated_total:,} cases")
    print(f"Our tally: {our_tally:,} cases")
    print(f"File total: {file_total:,} cases")
    print()
    
    if calculated_total != our_tally:
        print(f"❌ DISCREPANCY: {calculated_total - our_tally:,} cases")
    else:
        print("✅ NO DISCREPANCY")

if __name__ == "__main__":
    main() 