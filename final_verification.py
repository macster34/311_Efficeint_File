#!/usr/bin/env python3
import re

def extract_total_from_file(filename, category_name):
    """Extract total cases from analysis file"""
    try:
        with open(filename, 'r') as f:
            content = f.read()
            
            # Look for total cases in the file
            patterns = [
                rf"TOTAL {category_name.upper().replace(' & ', ' & ')}.*?(\d{{1,3}}(?:,\d{{3}})*)",
                rf"Total Cases: (\d{{1,3}}(?:,\d{{3}})*)",
                rf"Total.*?(\d{{1,3}}(?:,\d{{3}})*).*?cases",
                rf"TOTAL.*?(\d{{1,3}}(?:,\d{{3}})*).*?cases"
            ]
            
            for pattern in patterns:
                matches = re.findall(pattern, content, re.IGNORECASE | re.MULTILINE)
                if matches:
                    # Take the first match and convert to int
                    total_str = matches[0].replace(',', '')
                    return int(total_str)
            
            return None
    except FileNotFoundError:
        return None

def main():
    print("=== FINAL VERIFICATION - CORRECTED STATS vs ANALYSIS FILES ===")
    print()
    
    # Our final corrected statistics
    corrected_stats = {
        "Power Outage": 1286,
        "Storm Debris": 8802,
        "Flood & Drainage": 8436,
        "Maintenance": 13881,
        "Traffic & Infrastructure": 10044,
        "Nuisance & Code": 4263
    }
    
    # Analysis files to check
    analysis_files = {
        "Power Outage": "july_2024_power_outage_analysis.txt",
        "Storm Debris": "july_2024_storm_debris_analysis.txt", 
        "Flood & Drainage": "july_2024_flood_drainage_analysis.txt",
        "Maintenance": "july_2024_maintenance_analysis.txt",
        "Traffic & Infrastructure": "july_2024_traffic_infrastructure_analysis.txt",
        "Nuisance & Code": "july_2024_nuisance_code_analysis.txt"
    }
    
    print("FINAL COMPARISON:")
    print("=" * 60)
    print(f"{'Category':25} {'Corrected':8} {'File':8} {'Match':6}")
    print("=" * 60)
    
    all_match = True
    for category, filename in analysis_files.items():
        corrected_total = corrected_stats[category]
        file_total = extract_total_from_file(filename, category)
        
        if file_total is None:
            print(f"{category:25} {corrected_total:8,} {'N/A':8} {'❌':6}")
            all_match = False
        elif corrected_total == file_total:
            print(f"{category:25} {corrected_total:8,} {file_total:8,} {'✅':6}")
        else:
            print(f"{category:25} {corrected_total:8,} {file_total:8,} {'❌':6}")
            all_match = False
    
    print("=" * 60)
    if all_match:
        print("✅ ALL CORRECTED STATISTICS MATCH ANALYSIS FILES")
    else:
        print("❌ SOME CORRECTED STATISTICS DON'T MATCH ANALYSIS FILES")
    
    print()
    print("NOTES:")
    print("- Power Outage: Should be 1,286 (updated in file)")
    print("- Maintenance: Should be 13,881 (calculated from breakdown)")
    print("- Others: Should match analysis files exactly")

if __name__ == "__main__":
    main() 