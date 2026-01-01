import sqlite3

# Connect to database
conn = sqlite3.connect('cosmetics.db')
cursor = conn.cursor()

# New eyeshadow product data from init_products.py
eyeshadow_updates = [
    ("Chorlotte Palette", "09 neutral shades for everyday looks", 1899.00, "Charlotte Tilbury", "eyeshadow/01.png"),
    ("Rose Palette", "12 dark shades for smokey eye perfection", 1699.00, "Patrick Ta", "eyeshadow/02.png"),
    ("Golden Hour Palette", "Warm orange and pink tones", 1599.00, "Pretty Cool", "eyeshadow/03.png"),
    ("Rom And Better Palette", "10 cool-toned shades for blue undertones", 1399.00, "Rom And Better", "eyeshadow/04.png"),
    ("Flawless Eye Filter Palette", "All shimmer shades for party looks", 1799.00, "Star Aura", "eyeshadow/05.png"),
    ("Nude Eyeshadow Palette", "18 matte shades for professional looks", 1999.00, "Sephora India", "eyeshadow/06.png"),
    ("Multi Eye Color Palette", "Purple and pink berry shades", 1599.00, "Stylenanda", "eyeshadow/07.png"),
    ("Rose QuartzPalette", "Warm golden and bronze tones", 1699.00, "Sephora India", "eyeshadow/08.png"),
]

# Update each eyeshadow product
for name, description, price, brand, image_url in eyeshadow_updates:
    cursor.execute('''
        UPDATE products 
        SET name = ?, description = ?, price = ?, brand = ?
        WHERE image_url = ? AND category = 'Eyeshadow'
    ''', (name, description, price, brand, image_url))
    print(f"Updated: {name}")

conn.commit()
print("\n✅ Successfully updated all 8 eyeshadow products!")

# Verify the updates
cursor.execute("SELECT name, brand, price, description FROM products WHERE category = 'Eyeshadow' ORDER BY image_url")
products = cursor.fetchall()

print("\n📋 Current Eyeshadow Products in Database:")
print("-" * 80)
for product in products:
    print(f"Name: {product[0]}")
    print(f"Brand: {product[1]}")
    print(f"Price: ₹{product[2]:.2f}")
    print(f"Description: {product[3]}")
    print("-" * 80)

conn.close()
