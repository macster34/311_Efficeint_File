#!/usr/bin/env python3
"""
Script to sample descriptions from additional cases found in Nuisance & Code 
and Traffic & Infrastructure categories during re-categorization.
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
    
    # Other categories (simplified for this script)
    maintenance_types = ['Add a Can']
    flood_types = [
        'Water Main Valve', 'Water Meter', 'Fire Hydrant', 'Water Quality',
        'Water/Sewer/Drainage Billing', 'Sewer Manhole', 'Drainage System Violation',
        'Water or Ground Pollution', 'Poor Drainage', 'Minor Water Leak',
        'Water Playground Repair', 'Fountain Repair Urgent', 'Fountain Repair',
        'Pool Water Quality Control'
    ]
    
    if incident_type in maintenance_types:
        return 'Maintenance'
    elif incident_type in flood_types:
        return 'Flood & Drainage'
    else:
        return 'Other'

def main():
    print("=== SAMPLING ADDITIONAL CASES ===")
    print()
    
    # Load the remaining analysis file
    data = load_geojson('july_remaining_analysis.geojson')
    
    # Collect cases by category
    nuisance_cases = []
    traffic_cases = []
    
    for feature in data['features']:
        properties = feature['properties']
        category = categorize_case(properties)
        
        if category == 'Nuisance & Code':
            nuisance_cases.append({
                'incident_type': properties.get('Incident Case Type', ''),
                'description': properties.get('Description', ''),
                'case_number': properties.get('Case Number', '')
            })
        elif category == 'Traffic & Infrastructure':
            traffic_cases.append({
                'incident_type': properties.get('Incident Case Type', ''),
                'description': properties.get('Description', ''),
                'case_number': properties.get('Case Number', '')
            })
    
    print(f"NUISANCE & CODE CASES FOUND: {len(nuisance_cases):,}")
    print(f"TRAFFIC & INFRASTRUCTURE CASES FOUND: {len(traffic_cases):,}")
    print()
    
    # Sample Nuisance & Code cases
    print("=== NUISANCE & CODE SAMPLE DESCRIPTIONS ===")
    print("=" * 60)
    
    # Sample 20 random cases
    sample_nuisance = random.sample(nuisance_cases, min(20, len(nuisance_cases)))
    
    for i, case in enumerate(sample_nuisance, 1):
        print(f"{i}. Incident Type: {case['incident_type']}")
        print(f"   Case Number: {case['case_number']}")
        print(f"   Description: {case['description']}")
        print()
    
    # Sample Traffic & Infrastructure cases
    print("=== TRAFFIC & INFRASTRUCTURE SAMPLE DESCRIPTIONS ===")
    print("=" * 60)
    
    # Sample 20 random cases
    sample_traffic = random.sample(traffic_cases, min(20, len(traffic_cases)))
    
    for i, case in enumerate(sample_traffic, 1):
        print(f"{i}. Incident Type: {case['incident_type']}")
        print(f"   Case Number: {case['case_number']}")
        print(f"   Description: {case['description']}")
        print()
    
    # Show breakdown by incident type
    print("=== BREAKDOWN BY INCIDENT TYPE ===")
    print("=" * 40)
    
    print("NUISANCE & CODE INCIDENT TYPES:")
    nuisance_types_count = {}
    for case in nuisance_cases:
        incident_type = case['incident_type']
        nuisance_types_count[incident_type] = nuisance_types_count.get(incident_type, 0) + 1
    
    for incident_type, count in sorted(nuisance_types_count.items(), key=lambda x: x[1], reverse=True):
        print(f"  {incident_type}: {count:,} cases")
    
    print()
    print("TRAFFIC & INFRASTRUCTURE INCIDENT TYPES:")
    traffic_types_count = {}
    for case in traffic_cases:
        incident_type = case['incident_type']
        traffic_types_count[incident_type] = traffic_types_count.get(incident_type, 0) + 1
    
    for incident_type, count in sorted(traffic_types_count.items(), key=lambda x: x[1], reverse=True):
        print(f"  {incident_type}: {count:,} cases")

if __name__ == "__main__":
    main() 