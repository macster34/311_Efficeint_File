#!/usr/bin/env python3
"""
Comprehensive final tally and sample descriptions for all categories
with corrected totals from re-categorization.
"""

import json
import random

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
    
    # Power Outage cases
    power_types = [
        'Beryl Power Outage', 'Electrical Hazard', 'Lighting',
        'Traffic Signal Maintenance', 'Traffic Signals', 'Traffic Bridge/Freeway Lighting',
        'Traffic Signs', 'Street Hazard', 'Street Condition'
    ]
    
    if incident_type in power_types:
        return 'Power Outage'
    
    # Check for power keywords in description
    power_keywords = [
        'power', 'electrical', 'utility.*pole', 'pole.*utility', 'power.*line',
        'line.*power', 'transformer', 'light.*out', 'signal.*out'
    ]
    
    import re
    for keyword in power_keywords:
        if re.search(keyword, description):
            return 'Power Outage'
    
    # Storm Debris cases
    debris_types = ['Storm Debris Collection', 'Tree Removal', 'Tree Trim']
    
    if incident_type in debris_types:
        return 'Storm Debris'
    
    # Check for debris keywords in description
    debris_keywords = [
        'tree', 'branch', 'debris', 'storm', 'hurricane', 'beryl', 'fallen', 'down'
    ]
    
    for keyword in debris_keywords:
        if re.search(keyword, description):
            return 'Storm Debris'
    
    # Nuisance & Code cases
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
    
    # Traffic & Infrastructure cases
    traffic_types = [
        'Street Hazard', 'Traffic Signs', 'Parking Violation', 'Street Condition',
        'Pothole', 'Restoration Due to Utility Work', 'Traffic General',
        'Traffic Markings', 'Bridge and Barricade', 'Speed Cushion Repair',
        'Bike Lane Maintenance', 'Blocked Train Crossing', 'Traffic School Zone',
        'Malfunctioning Railroad Signal', 'Traffic Applications'
    ]
    
    if incident_type in traffic_types:
        return 'Traffic & Infrastructure'
    
    # Maintenance cases
    maintenance_types = [
        'Missed Garbage Pickup', 'Missed Recycling Pickup', 'Missed Heavy Trash Pickup',
        'Missed Yard Waste Pickup', 'Container Replacement', 'Container Repair',
        'New Resident Container', 'Container Placement', 'Recycling Participation NEW',
        'Recycling Cart Replace', 'Recycling Cart Repair', 'SWM Escalation',
        'Heavy Trash Violation', 'Add a Can'
    ]
    
    if incident_type in maintenance_types:
        return 'Maintenance'
    
    # Flood & Drainage cases
    flood_types = [
        'Flooding', 'Drainage', 'Water Leak', 'Sewer Wastewater', 'Water Service',
        'Water Main Valve', 'Water Meter', 'Fire Hydrant', 'Water Quality',
        'Water/Sewer/Drainage Billing', 'Sewer Manhole', 'Drainage System Violation',
        'Water or Ground Pollution', 'Poor Drainage', 'Minor Water Leak',
        'Water Playground Repair', 'Fountain Repair Urgent', 'Fountain Repair',
        'Pool Water Quality Control'
    ]
    
    if incident_type in flood_types:
        return 'Flood & Drainage'
    
    # If no match, keep as "Other"
    return 'Other'

def main():
    print("=== COMPREHENSIVE FINAL TALLY ===")
    print()
    
    # Load the summer data file
    data = load_geojson('summer_2024_311_data.geojson')
    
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
    
    # Collect cases by category
    categorized_cases = {
        'Power Outage': [],
        'Storm Debris': [],
        'Nuisance & Code': [],
        'Traffic & Infrastructure': [],
        'Maintenance': [],
        'Flood & Drainage': [],
        'Other': []
    }
    
    # Categorize each case
    for feature in data['features']:
        properties = feature['properties']
        
        # Only process July cases
        created_date = properties.get('Created Date Local', '')
        if not created_date or not created_date.startswith('2024-07'):
            continue
            
        category = categorize_case(properties)
        categories[category] += 1
        
        categorized_cases[category].append({
            'incident_type': properties.get('Incident Case Type', ''),
            'description': properties.get('Description', ''),
            'case_number': properties.get('Case Number', '')
        })
    
    # Print final corrected totals
    print("FINAL CORRECTED TOTALS:")
    print("=" * 50)
    for category, count in categories.items():
        print(f"{category}: {count:,} cases")
    
    print()
    print("EXPECTED TOTALS FROM ANALYSIS FILES:")
    print("=" * 50)
    print("Power Outage: 1,508 cases")
    print("Storm Debris: 9,054 cases")
    print("Nuisance & Code: 8,524 cases")
    print("Traffic & Infrastructure: 17,252 cases")
    print("Maintenance: 14,270 cases")
    print("Flood & Drainage: 9,443 cases")
    print("Other: ~2,852 cases")
    
    print()
    print("TOTAL JULY REPORTS: 59,133 cases")
    print("TOTAL CATEGORIZED:", sum(categories.values()))
    print("PERCENTAGE CATEGORIZED: {:.1f}%".format(sum(categories.values()) / 59133 * 100))
    
    print()
    print("=== SAMPLE DESCRIPTIONS BY CATEGORY ===")
    print()
    
    # Sample descriptions for each category
    for category in ['Power Outage', 'Storm Debris', 'Nuisance & Code', 'Traffic & Infrastructure', 'Maintenance', 'Flood & Drainage', 'Other']:
        cases = categorized_cases[category]
        if cases:
            print(f"{category.upper()} SAMPLE DESCRIPTIONS:")
            print("=" * 60)
            
            # Sample 10 random cases
            sample_cases = random.sample(cases, min(10, len(cases)))
            
            for i, case in enumerate(sample_cases, 1):
                print(f"{i}. Incident Type: {case['incident_type']}")
                print(f"   Case Number: {case['case_number']}")
                print(f"   Description: {case['description']}")
                print()
    
    print("=== BREAKDOWN BY INCIDENT TYPE ===")
    print("=" * 40)
    
    # Show breakdown by incident type for each category
    for category in ['Power Outage', 'Storm Debris', 'Nuisance & Code', 'Traffic & Infrastructure', 'Maintenance', 'Flood & Drainage']:
        cases = categorized_cases[category]
        if cases:
            print(f"\n{category.upper()} INCIDENT TYPES:")
            incident_types_count = {}
            for case in cases:
                incident_type = case['incident_type']
                incident_types_count[incident_type] = incident_types_count.get(incident_type, 0) + 1
            
            for incident_type, count in sorted(incident_types_count.items(), key=lambda x: x[1], reverse=True)[:10]:
                print(f"  {incident_type}: {count:,} cases")

if __name__ == "__main__":
    main() 