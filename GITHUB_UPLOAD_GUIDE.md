# GitHub Upload Guide

## Option 1: Using the Batch Script (Recommended)

1. **Install Git** (if not already installed):
   - Download from: https://git-scm.com/download/win
   - Install with default settings

2. **Run the batch script**:
   ```bash
   upload_to_github.bat
   ```

## Option 2: Manual Upload Steps

### Step 1: Install Git
- Download Git from: https://git-scm.com/download/win
- Install with default settings
- Restart your terminal/PowerShell

### Step 2: Configure Git (if first time)
```bash
git config --global user.name "Your Name"
git config --global user.email "your.email@example.com"
```

### Step 3: Initialize Repository
```bash
git init
```

### Step 4: Add Files
```bash
git add .
```

### Step 5: Create Initial Commit
```bash
git commit -m "Initial commit: 311 Hurricane Beryl Analysis Project"
```

### Step 6: Add Remote Repository
```bash
git remote add origin https://github.com/macster34/311_Efficeint_File.git
```

### Step 7: Push to GitHub
```bash
git branch -M main
git push -u origin main
```

## Option 3: Using GitHub Desktop

1. **Download GitHub Desktop**: https://desktop.github.com/
2. **Sign in** with your GitHub account
3. **Add existing repository**:
   - File → Add Local Repository
   - Browse to your project folder
   - Click "Add Repository"
4. **Publish repository**:
   - Click "Publish repository"
   - Repository name: `311_Efficeint_File`
   - Make sure it's set to "Public"
   - Click "Publish Repository"

## Option 4: Manual File Upload via GitHub Web Interface

1. Go to: https://github.com/macster34/311_Efficeint_File
2. Click "Add file" → "Upload files"
3. Drag and drop the following files:
   - All `.py` files
   - `README.md`
   - `.gitignore`
   - `CATEGORIZATION_KEYWORDS_AND_FILTERS.json`
   - `CATEGORIZATION_KEYWORDS_AND_FILTERS.txt`
   - `upload_to_github.bat`
   - `GITHUB_UPLOAD_GUIDE.md`
4. **DO NOT upload**:
   - Any `.geojson` files (too large)
   - Any `.txt` analysis files (excluded by .gitignore)
   - Any files with API keys or sensitive data
5. Add commit message: "Initial commit: 311 Hurricane Beryl Analysis Project"
6. Click "Commit changes"

## What Will Be Uploaded

### ✅ Files That WILL Be Uploaded:
- All Python scripts (`.py` files)
- `README.md` (project documentation)
- `.gitignore` (excludes sensitive data)
- `CATEGORIZATION_KEYWORDS_AND_FILTERS.json` (keyword definitions)
- `CATEGORIZATION_KEYWORDS_AND_FILTERS.txt` (keyword documentation)
- `upload_to_github.bat` (upload helper script)
- `GITHUB_UPLOAD_GUIDE.md` (this guide)

### ❌ Files That Will NOT Be Uploaded:
- `*.geojson` files (too large for GitHub)
- `*.txt` analysis files (excluded by .gitignore)
- `*.csv` files (excluded by .gitignore)
- `*.json` data files (excluded by .gitignore)
- Any files with API keys or sensitive data

## Repository Structure After Upload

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
├── README.md                          # Project documentation
├── upload_to_github.bat               # Upload helper script
└── GITHUB_UPLOAD_GUIDE.md             # This guide
```

## Security Notes

- ✅ API tokens and sensitive data are protected by `.gitignore`
- ✅ Large data files are excluded to keep repository manageable
- ✅ Only analysis scripts and methodology are shared
- ✅ No personal or sensitive information will be uploaded

## After Upload

Your repository will be available at:
**https://github.com/macster34/311_Efficeint_File.git**

The repository will contain:
- All your Python analysis scripts
- Complete documentation
- Keyword definitions and methodology
- Instructions for others to reproduce your analysis

## Troubleshooting

### If Git is not recognized:
1. Install Git from https://git-scm.com/download/win
2. Restart your terminal/PowerShell
3. Try the commands again

### If you get authentication errors:
1. Use GitHub Desktop instead
2. Or use the manual web upload method

### If files are too large:
1. The `.gitignore` file should prevent large files from being uploaded
2. If you still get errors, use the manual web upload method

## Next Steps

After uploading:
1. Share the repository link with others
2. Others can clone and run your analysis scripts
3. The methodology can be adapted for other disaster impact analyses
4. Your work is now preserved and shareable!
