# 🧹 Smart CSV Data Cleaner

## 📌 Project Overview
A Python command-line tool that cleans messy CSV files by removing duplicate rows, handling missing values, trimming extra spaces, and standardizing column names.

## 🎯 Objectives
- Clean messy CSV datasets.
- Remove duplicate records.
- Handle missing values.
- Standardize column names.
- Generate cleaned datasets automatically.

## ✨ Features
- CSV file processing
- Duplicate row removal
- Missing-value handling
- Extra-space removal
- Column-name standardization
- Empty-row removal
- Cleaning summary report
- Custom output filename

## ⚙️ Workflow
1. Provide an input CSV file.
2. Read the CSV data.
3. Standardize column names.
4. Clean values and remove empty rows.
5. Remove duplicate records.
6. Replace missing values.
7. Save the cleaned dataset.
8. Display a cleaning summary.

## 🛠️ Technologies Used
- Python
- csv
- argparse
- pathlib

## 📂 Project Structure

```text
smart-csv-data-cleaner/
├── main.py
├── requirements.txt
├── .gitignore
└── README.md
```

## 🚀 Installation

```bash
git clone https://github.com/ayushman-ece/smart-csv-data-cleaner.git
cd smart-csv-data-cleaner
```

No external packages are required.

## ▶️ Usage

Clean a CSV file:

```bash
python main.py sample.csv
```

Specify an output filename:

```bash
python main.py sample.csv -o clean_output.csv
```

## 🧠 Key Concepts Learned
- CSV processing
- Data cleaning
- Dictionaries
- Sets
- Duplicate detection
- File handling
- Command-line arguments
- Exception handling
- Data transformation

## ⚠️ Limitations
- Missing values are replaced with `N/A`.
- Duplicate rows are identified using all column values.
- No advanced data type validation.
- No graphical interface.

## 🔮 Future Improvements
- Add configurable missing-value strategies.
- Add numeric data validation.
- Generate cleaning reports in JSON.
- Add data visualization.
- Support Excel files.
- Add configurable duplicate detection.

## 👨‍💻 Author
**Ayushman Tiwari**

GitHub: [ayushman-ece](https://github.com/ayushman-ece)