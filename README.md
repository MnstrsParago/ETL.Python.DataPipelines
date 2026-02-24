# 🧼 **Product ETL Pipeline**

**Subject:** ETL (Extract, Transform, Load) with Regular Expressions  
**Name:** Abdanur

## 📌 Project Description
This project is a small ETL pipeline written in Python.  
It reads product data from a JSON file, extracts useful fields from messy text using regular expressions, cleans the values, and saves the result into an SQLite database.

## 💡 Features
- Reads products from a JSON file (up to 200 records)
- Extracts fields from unstructured descriptions:
  - brand / model
  - price / currency
  - country of origin
  - color / weight
  - product code
- Skips invalid or missing fields and handles common edge cases
- Saves cleaned data into `extracted_products.db` (SQLite)

## 📦 Technologies
- Python 3
- SQLite
- Regular Expressions (`re`)
- JSON

## 🚀 How to Run
1. Clone the repository:
   ```bash
   git clone https://github.com/MnstrsParago/ETL.Regex.ProductCatalog.git
   cd ETL.Regex.ProductCatalog
   ```
2. Make sure the input file `products_200.json` is in the correct location (or update the path in the script).
3. Run the ETL script:
   ```bash
   python extract_and_insert.py
   ```
4. After running, check the SQLite database file:
   - `extracted_products.db`

## 📘 Reflection
This project helped me practice working with real-world messy text data.  
Using regex for extraction was the hardest part, but it clearly showed how raw data can be transformed into a clean and structured database.
