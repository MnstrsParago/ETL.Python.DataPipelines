import re
import json
import sqlite3

def extract_fields(description):
    brand_model_match = re.search(r"^(.*?)\s+model\s+([A-Za-z0-9\-]+)", description)
    brand = brand_model_match.group(1) if brand_model_match else None
    model = brand_model_match.group(2) if brand_model_match else None

    price_match = re.search(r"Price:\s*(\d+(?:\.\d+)?|None)(?:\s*([A-Z]{2,3}))?", description)
    price_value = float(price_match.group(1)) if price_match and price_match.group(1) != "None" else None
    currency = price_match.group(2) if price_match else None

    origin_match = re.search(r"Origin:\s*(.+?)\.", description)
    country_origin = origin_match.group(1) if origin_match else None

    color_match = re.search(r"Color:\s*(.+?)\.", description)
    color = color_match.group(1) if color_match and color_match.group(1) != "Not specified" else None

    weight_match = re.search(r"Weight:\s*(\d+)\s*g", description)
    weight_g = int(weight_match.group(1)) if weight_match else None

    code_match = re.search(r"Code:\s*(\d+)", description)
    product_code = code_match.group(1) if code_match else None

    return {
        "brand": brand,
        "model": model,
        "price_value": price_value,
        "currency": currency,
        "country_origin": country_origin,
        "color": color,
        "weight_g": weight_g,
        "product_code": product_code
    }

with open(r'D:\Студент\Университет\Практика первого курса\products_200.json', 'r', encoding='utf-8') as f:
    products = json.load(f)

conn = sqlite3.connect('extracted_products.db')
cursor = conn.cursor()

cursor.execute('''
    CREATE TABLE IF NOT EXISTS extracted_products (
        id INTEGER PRIMARY KEY,
        brand TEXT,
        model TEXT,
        price_value REAL,
        currency TEXT,
        country_origin TEXT,
        color TEXT,
        weight_g INTEGER,
        product_code TEXT
    );
''')

for product in products:
    fields = extract_fields(product['description'])

    cursor.execute('''
        INSERT INTO extracted_products (
            id, brand, model, price_value, currency, country_origin,
            color, weight_g, product_code
        ) VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?)
    ''', (
        product['id'],
        fields['brand'],
        fields['model'],
        fields['price_value'],
        fields['currency'],
        fields['country_origin'],
        fields['color'],
        fields['weight_g'],
        fields['product_code']
    ))

conn.commit()
conn.close()

print("✅ Insertion completed!")
