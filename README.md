# SWYNEX Internship – Project 01

## Defensive Incident Response Lab (Simulated)

### 1. About the Project

This project is part of my **Cyber Security Incident Response Internship** in the **Cloud & Emerging Technology** domain at SWYNEX Technologies.

The objective of this project is to create an asset inventory using fictional cybersecurity alert data with Python and Pandas.

### 2. Tools Used

- Python
- Pandas Library
- CSV Files
- GitHub

### 3. Project Objectives

- Read the supplied fictional practice dataset.
- Identify unique lab assets.
- Group alert records by asset ID.
- Count Low, Medium, and High severity alerts.
- Identify event types and data sources.
- Generate an asset inventory report.
- Validate input data using Python.

### 4. Project Implementation

I used Python and Pandas to process the supplied practice dataset.

The script performs the following tasks:

1. Reads the original CSV dataset.
2. Groups alert records according to asset ID.
3. Calculates the total number of alerts for each asset.
4. Counts alerts based on severity levels.
5. Identifies event types and data sources.
6. Generates the final `inventory.csv` file.

### 5. Project Results

The project processed **24 fictional alert records** belonging to **3 fictional lab assets**.

| Asset ID | Alert Records |
|---|---:|
| LAB-01 | 9 |
| LAB-02 | 7 |
| LAB-03 | 8 |
| **Total** | **24** |

**Severity Summary:**

- Low: 8 alerts
- Medium: 10 alerts
- High: 6 alerts

### 6. Validation Results

The Python validation script was tested using three test cases.

| Test ID | Test Case | Result |
|---|---|---|
| T01 | Normal Input | PASS |
| T02 | Empty DataFrame | PASS |
| T03 | Invalid Severity | PASS |

**Validation Details:**

- T01: Checked normal input containing 24 records and 6 required columns.
- T02: Checked whether an empty DataFrame is detected.
- T03: Checked whether an invalid severity value (`urgent`) is detected.

**Note:** T02 tests an empty DataFrame in memory, not an empty CSV file.

### 7. Evidence Screenshots

The following screenshots are included as project execution evidence:

1. `Asset_Inventory_Output.png` – Generated asset inventory output.
2. `Python_Validation_Success.png` – Python validation results showing PASS status.

### 8. Learning Outcomes

Through this project, I learned:

- How to read and process CSV files using Python.
- How to use the Pandas library.
- How to group and summarize data.
- How to count security alerts based on severity.
- How to generate an asset inventory report.
- How to perform basic input validation.
- How to upload and manage project files using GitHub.

### 9. Assumptions and Limitations

- All practice data used in this project is fictional and simulated.
- Asset ownership details are fictional assumptions and are not verified real-world ownership information.
- This project does not involve a live security incident.
- The project is a basic learning exercise and is not a production-ready incident response system.
- Validation covers only the three test cases described above.

### 10. Conclusion

This project helped me understand the basic process of asset inventory creation and input validation in a simulated cybersecurity incident response environment.

It also improved my practical knowledge of Python, Pandas, CSV data processing, and GitHub.

**Internship:** SWYNEX Technologies  
**Program:** Cyber Security Incident Response Internship  
**Domain:** Cloud & Emerging Technology

**All data used in this project is fictional and intended for educational purposes only.**
