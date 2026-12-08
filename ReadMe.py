# CSV ⇄ JSON ⇄ XML File Converter

A simple command-line Python utility to convert structured data between **CSV**, **JSON**, and **XML** formats using Python's standard library.

## Features
* **JSON to CSV:** Converts JSON array/records into a comma-separated values (`.csv`) file.
* **CSV to JSON:** Reads a `.csv` file and exports formatted JSON (`.json`).
* **JSON to XML:** Converts JSON records into a structured XML (`.xml`) file with indentation and XML declaration.
* **Interactive CLI Menu:** Easy-to-use terminal menu with input file validation and error handling.

## Project Structure
```text
csv-json-xml-converter/
├── converter.py     # Main Python script with conversion functions & CLI menu
├── data.json        # Sample input JSON file
└── README.md        # Project documentation
```

## Prerequisites
* **Python 3.9+** (uses `ET.indent`, included in Python's built-in `xml.etree.ElementTree` module; no third-party packages required)

## How to Run
1. Open a terminal or command prompt in the project folder.
2. Run the script:
   ```bash
   python converter.py
   ```
3. Choose an option from the menu (`1` to `4`) and enter the input and output file names when prompted.

### Sample `data.json`
```json
[
  {
    "name": "Ayan",
    "city": "Nadiad",
    "age": 21
  }
]
```

## Notes
* Make sure the input file exists in the same directory (or provide a valid path) before converting.
* Output files (`output.csv`, `from_csv.json`, `output.xml`) are generated automatically upon successful conversion.
*