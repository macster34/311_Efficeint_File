#!/usr/bin/env python3
"""
Script to re-categorize cases from the "Other" category into their proper categories.
This will handle the 8,472 cases that should have been categorized earlier.
"""

import json
import re

def load_geojson(filename):
    """Load GeoJSON file"""
    with open(filename, 'r') as f:
        return json.load(f)

def categorize_case(properties):
    """Categorize a case based on its incident type and description"""
    incident_type = properties.get('Incident Case Type', '')
    description = properties.get('Description', '')
    
    # Handle null description
    if description is None:
        description = ''
    else:
        description = description.lower()
    
    # Nuisance & Code cases (3,407 cases)
    nuisance_types = [
        'Nuisance On Property', 'Health Code', 'Building Code Violation',
        'Trash Dumping or Illegal Dumpsite', 'MultiFamily Habitability Violation',
        'Fire Code Complaint', 'Junk Motor Vehicle', 'Bandit Sign',
        'Nuisance on Commercial Property', 'Sign Code Violation'
    ]
    
    if incident_type in nuisance_types:
        return 'Nuisance & Code'
    
    # Check for graffiti cases
    if 'graffiti' in incident_type.lower():
        return 'Nuisance & Code'
    
    # Traffic & Infrastructure cases (3,410 cases)
    traffic_types = [
        'Street Hazard', 'Traffic Signs', 'Parking Violation', 'Street Condition',
        'Pothole', 'Restoration Due to Utility Work', 'Traffic General',
        'Traffic Markings', 'Bridge and Barricade', 'Speed Cushion Repair',
        'Bike Lane Maintenance', 'Blocked Train Crossing', 'Traffic School Zone',
        'Malfunctioning Railroad Signal', 'Traffic Applications'
    ]
    
    if incident_type in traffic_types:
        return 'Traffic & Infrastructure'
    
    # Maintenance cases (389 cases)
    maintenance_types = [
        'Add a Can'
    ]
    
    if incident_type in maintenance_types:
        return 'Maintenance'
    
    # Flood & Drainage cases (1,047 cases)
    flood_types = [
        'Water Main Valve', 'Water Meter', 'Fire Hydrant', 'Water Quality',
        'Water/Sewer/Drainage Billing', 'Sewer Manhole', 'Drainage System Violation',
        'Water or Ground Pollution', 'Poor Drainage', 'Minor Water Leak',
        'Water Playground Repair', 'Fountain Repair Urgent', 'Fountain Repair',
        'Pool Water Quality Control'
    ]
    
    if incident_type in flood_types:
        return 'Flood & Drainage'
    
    # Power-related cases (222 cases) - already handled separately
    power_keywords = [
        'power', 'electrical', 'utility.*pole', 'pole.*utility', 'power.*line',
        'line.*power', 'transformer', 'light.*out', 'signal.*out'
    ]
    
    for keyword in power_keywords:
        if re.search(keyword, description):
            return 'Power Outage'
    
    # Storm debris cases (252 cases) - already handled separately
    debris_keywords = [
        'tree', 'branch', 'debris', 'storm', 'hurricane', 'beryl', 'fallen', 'down'
    ]
    
    for keyword in debris_keywords:
        if re.search(keyword, description):
            return 'Storm Debris'
    
    # If no match, keep as "Other"
    return 'Other'

def main():
    print("=== RECATEGORIZING 'OTHER' CASES ===")
    print()
    
    # Load the remaining analysis file
    data = load_geojson('july_remaining_analysis.geojson')
    
    # Initialize counters
    categories = {
        'Power Outage': 0,
        'Storm Debris': 0,
        'Nuisance & Code': 0,
        'Traffic & Infrastructure': 0,
        'Maintenance': 0,
        'Flood & Drainage': 0,
        'Other': 0
    }
    
    # Categorize each case
    for feature in data['features']:
        properties = feature['properties']
        category = categorize_case(properties)
        categories[category] += 1
    
    # Print results
    print("RECATEGORIZATION RESULTS:")
    print("=" * 50)
    for category, count in categories.items():
        print(f"{category}: {count:,} cases")
    
    print()
    print("EXPECTED TOTALS:")
    print("=" * 50)
    print("Power Outage: 222 cases (from power_debris_other_summary.txt)")
    print("Storm Debris: 252 cases (from power_debris_other_summary.txt)")
    print("Nuisance & Code: 3,407 cases (from july_2024_other_analysis.txt)")
    print("Traffic & Infrastructure: 3,410 cases (from july_2024_other_analysis.txt)")
    print("Maintenance: 389 cases (from july_2024_other_analysis.txt)")
    print("Flood & Drainage: 1,047 cases (from july_2024_other_analysis.txt)")
    print("Other: ~3,475 cases (remaining miscellaneous)")
    
    print()
    print("TOTAL CASES PROCESSED:", sum(categories.values()))
    print("TOTAL EXPECTED:", 222 + 252 + 3407 + 3410 + 389 + 1047 + 3475)

if __name__ == "__main__":
    main() 