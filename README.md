# 311 Efficient File - Hurricane Beryl Impact Analysis

## Overview

This repository contains Python scripts and analysis tools for categorizing and analyzing Houston 311 service request data, with a specific focus on Hurricane Beryl's impact during the summer of 2024.

## Project Purpose

The project analyzes 311 service requests from June, July, and August 2024 to understand the impact of Hurricane Beryl (which made landfall on July 8, 2024) on Houston's infrastructure and services.

## Methodology

### Categorization System

The analysis uses a **7-category classification system** with priority-based filtering:

1. **Power Outage** (Priority 1) - Electrical infrastructure issues
2. **Storm Debris** (Priority 2) - Storm-related debris collection and tree damage
3. **Traffic & Infrastructure** (Priority 3) - Traffic-related issues and street infrastructure
4. **Maintenance** (Priority 4) - Garbage pickup, recycling, and container services
5. **Nuisance & Code** (Priority 5) - Property nuisances, code violations, and illegal activities
6. **Flood & Drainage** (Priority 6) - Water-related issues including flooding, drainage, and sewer problems
7. **Other** (Priority 7) - All remaining cases that don't match any of the above categories

### Filtering Logic

- **Incident Type Filtering**: All categories use incident type matching for efficiency
- **Keyword Filtering**: Power Outage and Storm Debris categories also use regex-based keyword matching for comprehensive coverage
- **Priority-Based**: Categories are checked in priority order to ensure non-overlapping classification

## Key Scripts

### Universal Filtering Script

**`create_comprehensive_geojson.py`** - The main universal script that applies categorization logic to any month:

```bash
python3 create_comprehensive_geojson.py june
python3 create_comprehensive_geojson.py july
python3 create_comprehensive_geojson.py august
```

**Features:**
- Applies same keyword filtering logic to all months
- Creates standardized GeoJSON output files
- Adds Category, Subcategory, and Hurricane_Related fields
- Generates comprehensive datasets for mapping and analysis

### Analysis Scripts

- **`comprehensive_final_tally.py`** - Final categorization and counting
- **`recategorize_other_cases.py`** - Re-categorizes cases from "Other" category
- **`sample_power_cases.py`** - Samples power outage cases for validation
- **`sample_all_categories.py`** - Samples cases from all categories
- **`verify_unique_cases.py`** - Verifies case uniqueness across categories

### Utility Scripts

- **`tally_categories.py`** - Quick category counting
- **`detailed_tally.py`** - Detailed statistical analysis
- **`quick_count.py`** - Fast case counting
- **`verify_analysis.py`** - Validates analysis results
- **`maintenance_check.py`** - Checks for discrepancies
- **`final_corrected_tally.py`** - Final corrected statistics
- **`final_verification.py`** - Final verification against analysis files
- **`simple_verification.py`** - Simple verification checks

## Data Sources

- **Primary Data**: `311_EFFICIENT_SOURCE_FILE.geojson` (245MB)
- **Summer Data**: `summer_2024_311_data.geojson` (101MB)
- **Monthly Datasets**: Individual GeoJSON files for each month

## Hurricane Beryl Analysis

### Key Findings

**July 2024 (Hurricane Impact Period):**
- Total 311 calls: 59,133 (53.7% above average)
- Power Outage cases: 4,828 (8.2% of all requests)
- Storm Debris cases: 22,242 (37.6% of all requests)
- Flood & Drainage cases: 7,782 (13.2% of all requests)

**June 2024 (Pre-Hurricane Baseline):**
- Total 311 calls: 41,631
- Power Outage cases: 1,915 (4.6% of all requests)
- Storm Debris cases: 10,190 (24.5% of all requests)

**August 2024 (Recovery Period):**
- Total 311 calls: 45,000
- Power Outage cases: 2,898 (6.4% of all requests)
- Storm Debris cases: 11,044 (24.6% of all requests)

## Installation and Usage

### Prerequisites

- Python 3.7+
- Required packages: `json`, `re`, `sys`

### Setup

1. Clone the repository:
```bash
git clone https://github.com/macster34/311_Efficeint_File.git
cd 311_Efficeint_File
```

2. Ensure your data files are in the project directory:
   - `311_EFFICIENT_SOURCE_FILE.geojson`
   - `summer_2024_311_data.geojson`

3. Run the universal categorization script:
```bash
python3 create_comprehensive_geojson.py july
```

### Output Files

The script generates:
- `{Month}_Comprehensive_Category_Dataset.geojson` - Categorized data for mapping
- Console output with category breakdowns and statistics

## File Structure

```
311_Efficeint_File/
├── create_comprehensive_geojson.py    # Universal filtering script
├── comprehensive_final_tally.py       # Final categorization
├── recategorize_other_cases.py        # Re-categorization
├── sample_power_cases.py              # Power case sampling
├── sample_all_categories.py           # All category sampling
├── verify_unique_cases.py             # Case verification
├── tally_categories.py                # Quick counting
├── detailed_tally.py                  # Detailed analysis
├── quick_count.py                     # Fast counting
├── verify_analysis.py                 # Analysis verification
├── maintenance_check.py               # Discrepancy checking
├── final_corrected_tally.py           # Final statistics
├── final_verification.py              # Final verification
├── simple_verification.py             # Simple verification
├── CATEGORIZATION_KEYWORDS_AND_FILTERS.json  # Keyword definitions
├── CATEGORIZATION_KEYWORDS_AND_FILTERS.txt   # Keyword documentation
├── .gitignore                         # Git ignore rules
└── README.md                          # This file
```

## Data Privacy and Security

- API tokens and sensitive data are excluded via `.gitignore`
- Large data files (GeoJSON, CSV, TXT) are excluded to keep repository size manageable
- Analysis scripts and methodology are shared for reproducibility

## Contributing

This project is designed for analyzing Hurricane Beryl's impact on Houston's 311 services. The methodology can be adapted for other disaster impact analyses.

## License

This project is for research and analysis purposes related to Hurricane Beryl's impact on Houston infrastructure and services.

## Contact

For questions about the analysis methodology or scripts, please refer to the code documentation and analysis files.
