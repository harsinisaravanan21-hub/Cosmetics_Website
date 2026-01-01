import sqlite3

# Connect to database
conn = sqlite3.connect('cosmetics.db')
cursor = conn.cursor()

# New blush product names from init_products.py
blush_updates = [
    ("SUQQU Pure Color Blush", "Soft pink blush for natural flush", 899.00, "SUQQU", "blush/01.png"),
    ("Blush De Beaute", "Warm peach shade for healthy glow", 949.00, "GUCCI", "blush/02.png"),
    ("Cheeky Rose Blush", "Deep berry for dramatic cheeks", 799.00, "Winky Lux", "blush/03.png"),
    ("Glow Blush", "Vibrant coral for summer looks", 699.00, "Dior Forever", "blush/04.png"),
    ("L'Orchidee Blush", "Subtle shimmer with nude base", 849.00, "L'Orchidee Coral", "blush/05.png"),
]

# Update each blush product
for name, description, price, brand, image_url in blush_updates:
    cursor.execute('''
        UPDATE products 
        SET name = ?, description = ?, price = ?, brand = ?
        WHERE image_url = ? AND category = 'Blush'
    ''', (name, description, price, brand, image_url))
    print(f"Updated: {name}")

conn.commit()
print("\n✅ Successfully updated all 5 blush products!")

# Verify the updates
cursor.execute("SELECT name, brand, price, image_url FROM products WHERE category = 'Blush' ORDER BY image_url")
products = cursor.fetchall()

print("\n📋 Current Blush Products in Database:")
print("-" * 80)
for product in products:
    print(f"Name: {product[0]}")
    print(f"Brand: {product[1]}")
    print(f"Price: ₹{product[2]:.2f}")
    print(f"Image: {product[3]}")
    print("-" * 80)

conn.close()
