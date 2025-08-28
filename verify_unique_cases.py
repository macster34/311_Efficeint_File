#!/usr/bin/env python3
"""
Script to verify that case numbers are unique across all categories
and check for any duplicates before creating the comprehensive GeoJSON.
"""

import json
import re
from collections import defaultdict

def load_geojson(filename):
    """Load GeoJSON file"""
    try:
        with open(filename, 'r') as f:
            return json.load(f)
    except FileNotFoundError:
        print(f"Warning: {filename} not found")
        return None

def extract_case_numbers_from_txt(filename):
    """Extract case numbers from analysis text files"""
    case_numbers = set()
    try:
        with open(filename, 'r') as f:
            content = f.read()
            # Look for case number patterns like: 2400270368, 292677-2400314649, etc.
            # Pattern: numbers with possible prefix and dash
            pattern = r'\b\d{9,10}\b|\b\d{6}-\d{10}\b'
            matches = re.findall(pattern, content)
            case_numbers.update(matches)
            print(f"Found {len(matches)} case numbers in {filename}")
    except FileNotFoundError:
        print(f"Warning: {filename} not found")
    return case_numbers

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

    for keyword in power_keywords:
        if re.search(keyword, description):
            return 'Power Outage'

    # Storm Debris cases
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
    print("=== VERIFYING UNIQUE CASE NUMBERS ===")
    print()

    # Load the summer data file
    data = load_geojson('summer_2024_311_data.geojson')
    if not data:
        print("Error: Could not load summer_2024_311_data.geojson")
        return

    # Initialize tracking
    categories = {
        'Power Outage': set(),
        'Storm Debris': set(),
        'Nuisance & Code': set(),
        'Traffic & Infrastructure': set(),
        'Maintenance': set(),
        'Flood & Drainage': set(),
        'Other': set()
    }

    # Track all case numbers to check for duplicates
    all_case_numbers = set()
    duplicate_cases = defaultdict(list)

    # Process each case
    for feature in data['features']:
        properties = feature['properties']

        # Only process July cases
        created_date = properties.get('Created Date Local', '')
        if not created_date or not created_date.startswith('2024-07'):
            continue

        case_number = properties.get('Case Number', '')
        if not case_number:
            continue

        category = categorize_case(properties)
        categories[category].add(case_number)
        all_case_numbers.add(case_number)

        # Check for duplicates across categories
        for other_category, other_cases in categories.items():
            if other_category != category and case_number in other_cases:
                duplicate_cases[case_number].append((category, other_category))

    # Print results
    print("CATEGORY TOTALS:")
    print("=" * 50)
    for category, cases in categories.items():
        print(f"{category}: {len(cases):,} cases")

    print()
    print("DUPLICATE CHECK:")
    print("=" * 50)
    
    if duplicate_cases:
        print(f"❌ FOUND {len(duplicate_cases)} DUPLICATE CASE NUMBERS:")
        for case_num, categories_list in list(duplicate_cases.items())[:10]:  # Show first 10
            print(f"  Case {case_num} appears in: {', '.join([cat for cat, _ in categories_list])}")
        if len(duplicate_cases) > 10:
            print(f"  ... and {len(duplicate_cases) - 10} more duplicates")
    else:
        print("✅ NO DUPLICATE CASE NUMBERS FOUND")

    print()
    print("TOTAL UNIQUE CASE NUMBERS:", len(all_case_numbers))
    print("TOTAL CATEGORIZED CASES:", sum(len(cases) for cases in categories.values()))

    # Check for any cases that might be in multiple categories
    print()
    print("CROSS-CATEGORY ANALYSIS:")
    print("=" * 50)
    
    # Check for overlapping case numbers between categories
    category_names = list(categories.keys())
    overlaps = []
    
    for i, cat1 in enumerate(category_names):
        for cat2 in category_names[i+1:]:
            intersection = categories[cat1] & categories[cat2]
            if intersection:
                overlaps.append((cat1, cat2, len(intersection)))
    
    if overlaps:
        print("❌ FOUND OVERLAPS BETWEEN CATEGORIES:")
        for cat1, cat2, count in overlaps:
            print(f"  {cat1} ∩ {cat2}: {count} cases")
    else:
        print("✅ NO OVERLAPS BETWEEN CATEGORIES")

    # Verify against our expected totals
    print()
    print("VERIFICATION AGAINST EXPECTED TOTALS:")
    print("=" * 50)
    
    expected_totals = {
        'Power Outage': 1508,
        'Storm Debris': 9054,
        'Nuisance & Code': 8524,
        'Traffic & Infrastructure': 17252,
        'Maintenance': 14270,
        'Flood & Drainage': 9443,
        'Other': 2852
    }
    
    for category in categories:
        actual = len(categories[category])
        expected = expected_totals.get(category, 0)
        diff = actual - expected
        status = "✅" if diff == 0 else "❌"
        print(f"{status} {category}: {actual:,} (expected {expected:,}, diff: {diff:+d})")

    print()
    if not duplicate_cases and not overlaps:
        print("🎉 DATA INTEGRITY VERIFIED - READY FOR GEOJSON CREATION")
    else:
        print("⚠️  DATA INTEGRITY ISSUES FOUND - NEED TO RESOLVE BEFORE GEOJSON CREATION")

if __name__ == "__main__":
    main() 