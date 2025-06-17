# 🧼 **Product ETL Pipeline**

**Subject:** Educational Practice  
**Name:** Ayazbek Abdanur

## 📌 Project Description

This project demonstrates a basic **ETL (Extract, Transform, Load)** pipeline using Python. The goal was to extract meaningful fields from unstructured product descriptions stored in a JSON file, transform them into structured format through parsing and cleaning, and finally load the results into a local SQLite database.

The task mirrors the kind of data cleaning and ingestion processes used in real-world analytics and warehousing pipelines, with a focus on string manipulation, regular expressions, and database operations.

## 💡 Features

* 📦 Parses raw product descriptions to extract:

  * Brand and Model
  * Price and Currency
  * Country of Origin
  * Color and Weight
  * Product Code
* 🧼 Skips invalid/missing fields and handles common edge cases
* 🗃️ Stores clean data into a structured SQLite database (`extracted_products.db`)
* 🧪 Handles up to 200 records from a JSON source file
* ✅ Output confirmation on successful data load

## 📦 Technologies

* **Python 3**
* **SQLite**
* **Regular Expressions (`re` module)**
* **JSON processing**

## 🚀 How to Run

1. Make sure your environment has **Python 3.x** installed.

2. Clone the repository:

   ```bash
   git clone https://github.com/MnstrsParago/EDU.PRACTICE.Product_ETL.git
   cd EDU.PRACTICE.Product_ETL
   ```

3. Place the `products_200.json` file in the expected path or modify the path in the script.

4. Run the ETL script:

   ```bash
   python extract_and_insert.py
   ```

5. After running, the output will be saved in `extracted_products.db`, which can be opened using any SQLite browser or tool.

## 📘 Reflection

This project is a hands-on implementation of a data pipeline — similar to filtering water: raw product data is extracted, cleaned, normalized, and finally stored in a clean, structured format.

Even though working with unstructured text using regular expressions was a challenging part, the result proved to be rewarding. I now have a much deeper understanding of how data pipelines work and how to build one from scratch using Python.
