#!/usr/bin/env python3
"""
Script to sample diverse cases from all categories to understand what the automated script is categorizing.
"""

import json
import random

def load_geojson(filename):
    """Load GeoJSON file"""
    try:
        with open(filename, 'r') as f:
            return json.load(f)
    except FileNotFoundError:
        print(f"Error: {filename} not found")
        return None

def categorize_case(properties):
    """Same categorization logic as the automated script"""
    incident_type = properties.get('Incident Case Type', '')
    description = properties.get('Description', '')

    # Handle null description
    if description is None:
        description = ''
    else:
        description = description.lower()

    # POWER OUTAGE CATEGORY (Priority 1)
    power_types = [
        'Beryl Power Outage', 'Electrical Hazard', 'Lighting',
        'Traffic Signal Maintenance', 'Traffic Signals', 'Traffic Bridge/Freeway Lighting'
    ]
    
    if incident_type in power_types:
        return 'Power Outage'

    # Check for power keywords in description
    power_keywords = [
        'power out', 'electrical out', 'lights out', 'outage',
        'traffic.*light.*out', 'street light.*out', 'signal.*out',
        'tree.*power', 'branch.*power', 'power.*line', 'line.*down',
        'utility.*pole', 'transformer', 'electrical.*hazard'
    ]

    import re
    for keyword in power_keywords:
        if re.search(keyword, description):
            return 'Power Outage'

    # STORM DEBRIS CATEGORY (Priority 2)
    debris_types = ['Storm Debris Collection', 'Tree Removal', 'Tree Trim']
    
    if incident_type in debris_types:
        return 'Storm Debris'

    # Check for debris keywords in description
    debris_keywords = [
        'storm.*debris', 'hurricane.*debris', 'beryl.*debris',
        'storm.*tree', 'hurricane.*tree', 'beryl.*tree',
        'fallen', 'down', 'tree', 'branch', 'debris'
    ]

    for keyword in debris_keywords:
        if re.search(keyword, description):
            return 'Storm Debris'

    # TRAFFIC & INFRASTRUCTURE CATEGORY (Priority 3)
    traffic_types = [
        'Street Hazard', 'Traffic Signs', 'Parking Violation', 'Street Condition',
        'Pothole', 'Restoration Due to Utility Work', 'Traffic General',
        'Traffic Markings', 'Bridge and Barricade', 'Speed Cushion Repair',
        'Bike Lane Maintenance', 'Blocked Train Crossing', 'Traffic School Zone',
        'Malfunctioning Railroad Signal', 'Traffic Applications'
    ]

    if incident_type in traffic_types:
        return 'Traffic & Infrastructure'

    # MAINTENANCE CATEGORY (Priority 4)
    maintenance_types = [
        'Missed Garbage Pickup', 'Missed Recycling Pickup', 'Missed Heavy Trash Pickup',
        'Missed Yard Waste Pickup', 'Container Replacement', 'Container Repair',
        'New Resident Container', 'Container Placement', 'Recycling Participation NEW',
        'Recycling Cart Replace', 'Recycling Cart Repair', 'SWM Escalation',
        'Heavy Trash Violation', 'Add a Can'
    ]

    if incident_type in maintenance_types:
        return 'Maintenance'

    # NUISANCE & CODE CATEGORY (Priority 5)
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

    # FLOOD & DRAINAGE CATEGORY (Priority 6)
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
    print("=== SAMPLING ALL CATEGORIES FROM AUTOMATED CATEGORIZATION ===")
    print()

    # Load the summer data file
    data = load_geojson('summer_2024_311_data.geojson')
    if not data:
        return

    # Collect cases by category
    categories = {
        'Storm Debris': [],
        'Traffic & Infrastructure': [],
        'Maintenance': [],
        'Nuisance & Code': [],
        'Flood & Drainage': [],
        'Other': []
    }

    # Process each case
    for feature in data['features']:
        properties = feature['properties']

        # Only process July cases
        created_date = properties.get('Created Date Local', '')
        if not created_date or not created_date.startswith('2024-07'):
            continue

        category = categorize_case(properties)
        if category in categories:
            categories[category].append({
                'case_number': properties.get('Case Number', ''),
                'incident_type': properties.get('Incident Case Type', ''),
                'description': properties.get('Description', ''),
                'address': properties.get('Incident Address', ''),
                'created_date': created_date
            })

    # Sample and display for each category
    for category_name, cases in categories.items():
        print(f"=== {category_name.upper()} ===")
        print(f"Total cases: {len(cases):,}")
        print("=" * 60)
        
        if cases:
            # Sample 4 diverse cases
            sample_cases = random.sample(cases, min(4, len(cases)))
            
            for i, case in enumerate(sample_cases, 1):
                print(f"{i}. CASE NUMBER: {case['case_number']}")
                print(f"   INCIDENT TYPE: {case['incident_type']}")
                print(f"   ADDRESS: {case['address']}")
                print(f"   CREATED DATE: {case['created_date']}")
                print(f"   DESCRIPTION: {case['description']}")
                print()
        
        print()

if __name__ == "__main__":
    main() 