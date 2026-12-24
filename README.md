# CSV Data Cleaner

A beginner-friendly Python project that cleans CSV datasets
using the Pandas library.

## Features

- Reads CSV files
- Identifies missing values
- Removes duplicate rows
- Removes rows with missing marks
- Saves the cleaned dataset as a new CSV file

## Technologies Used

- Python
- Pandas
- Git and GitHub

## Project Structure

```text
csv-data-cleaner/
├── data/
│   └── sample.csv
├── output/
│   └── cleaned.csv
├── cleaner.py
├── requirements.txt
├── .gitignore
└── README.md
```

## How to Run

1. Clone the repository.
2. Open the project folder.
3. Install the required dependencies:

   pip install -r requirements.txt

4. Run the Python script:

   python cleaner.py

## Example

The original dataset contains duplicate records and
missing marks. The script removes these records and
produces a cleaned CSV file.

## Learning Outcomes

- CSV file handling
- Data cleaning using Pandas
- Handling missing values
- Removing duplicate records
- Using Git and GitHub