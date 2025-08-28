#!/usr/bin/env python3
"""
Script to sample diverse power outage cases from the automated categorization
to understand what the script is including and why numbers differ from our analysis.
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

    # Other categories (simplified for this script)
    debris_types = ['Storm Debris Collection', 'Tree Removal', 'Tree Trim']
    traffic_types = [
        'Street Hazard', 'Traffic Signs', 'Parking Violation', 'Street Condition',
        'Pothole', 'Restoration Due to Utility Work', 'Traffic General',
        'Traffic Markings', 'Bridge and Barricade', 'Speed Cushion Repair',
        'Bike Lane Maintenance', 'Blocked Train Crossing', 'Traffic School Zone',
        'Malfunctioning Railroad Signal', 'Traffic Applications'
    ]
    maintenance_types = [
        'Missed Garbage Pickup', 'Missed Recycling Pickup', 'Missed Heavy Trash Pickup',
        'Missed Yard Waste Pickup', 'Container Replacement', 'Container Repair',
        'New Resident Container', 'Container Placement', 'Recycling Participation NEW',
        'Recycling Cart Replace', 'Recycling Cart Repair', 'SWM Escalation',
        'Heavy Trash Violation', 'Add a Can'
    ]
    nuisance_types = [
        'Nuisance On Property', 'Health Code', 'Building Code Violation',
        'Trash Dumping or Illegal Dumpsite', 'MultiFamily Habitability Violation',
        'Fire Code Complaint', 'Junk Motor Vehicle', 'Bandit Sign',
        'Nuisance on Commercial Property', 'Sign Code Violation'
    ]
    flood_types = [
        'Flooding', 'Drainage', 'Water Leak', 'Sewer Wastewater', 'Water Service',
        'Water Main Valve', 'Water Meter', 'Fire Hydrant', 'Water Quality',
        'Water/Sewer/Drainage Billing', 'Sewer Manhole', 'Drainage System Violation',
        'Water or Ground Pollution', 'Poor Drainage', 'Minor Water Leak',
        'Water Playground Repair', 'Fountain Repair Urgent', 'Fountain Repair',
        'Pool Water Quality Control'
    ]

    if incident_type in debris_types:
        return 'Storm Debris'
    elif incident_type in traffic_types:
        return 'Traffic & Infrastructure'
    elif incident_type in maintenance_types:
        return 'Maintenance'
    elif incident_type in nuisance_types or 'graffiti' in incident_type.lower():
        return 'Nuisance & Code'
    elif incident_type in flood_types:
        return 'Flood & Drainage'
    else:
        return 'Other'

def main():
    print("=== SAMPLING POWER OUTAGE CASES FROM AUTOMATED CATEGORIZATION ===")
    print()

    # Load the summer data file
    data = load_geojson('summer_2024_311_data.geojson')
    if not data:
        return

    # Collect power outage cases
    power_cases = []
    incident_type_counts = {}

    for feature in data['features']:
        properties = feature['properties']

        # Only process July cases
        created_date = properties.get('Created Date Local', '')
        if not created_date or not created_date.startswith('2024-07'):
            continue

        category = categorize_case(properties)
        if category == 'Power Outage':
            incident_type = properties.get('Incident Case Type', '')
            incident_type_counts[incident_type] = incident_type_counts.get(incident_type, 0) + 1
            
            power_cases.append({
                'case_number': properties.get('Case Number', ''),
                'incident_type': incident_type,
                'description': properties.get('Description', ''),
                'address': properties.get('Incident Address', ''),
                'created_date': created_date
            })

    print(f"TOTAL POWER OUTAGE CASES FOUND: {len(power_cases):,}")
    print()

    # Show breakdown by incident type
    print("BREAKDOWN BY INCIDENT TYPE:")
    print("=" * 50)
    for incident_type, count in sorted(incident_type_counts.items(), key=lambda x: x[1], reverse=True):
        print(f"{incident_type}: {count:,} cases")

    print()
    print("DIVERSE SAMPLE OF POWER OUTAGE CASES:")
    print("=" * 60)

    # Sample diverse cases
    if power_cases:
        # Sample 20 random cases
        sample_cases = random.sample(power_cases, min(20, len(power_cases)))

        for i, case in enumerate(sample_cases, 1):
            print(f"{i}. CASE NUMBER: {case['case_number']}")
            print(f"   INCIDENT TYPE: {case['incident_type']}")
            print(f"   ADDRESS: {case['address']}")
            print(f"   CREATED DATE: {case['created_date']}")
            print(f"   DESCRIPTION: {case['description']}")
            print()

    # Show some examples of why cases might be miscategorized
    print("POTENTIAL MISCLASSIFICATION EXAMPLES:")
    print("=" * 50)
    
    # Look for cases that might be miscategorized
    potential_miscategorized = []
    
    for case in power_cases:
        description = case['description'].lower()
        incident_type = case['incident_type'].lower()
        
        # Look for cases that might not actually be power-related
        if any(keyword in description for keyword in ['garbage', 'trash', 'recycling', 'container']):
            potential_miscategorized.append(case)
        elif 'lighting' in incident_type and not any(power_word in description for power_word in ['power', 'electrical', 'out', 'broken']):
            potential_miscategorized.append(case)
    
    if potential_miscategorized:
        print(f"Found {len(potential_miscategorized)} potentially miscategorized cases:")
        for i, case in enumerate(potential_miscategorized[:10], 1):
            print(f"{i}. {case['incident_type']} - {case['description'][:100]}...")
    else:
        print("No obvious miscategorizations found in sample.")

if __name__ == "__main__":
    main() 