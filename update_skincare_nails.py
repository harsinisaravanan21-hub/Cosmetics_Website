import sqlite3

# Connect to database
conn = sqlite3.connect('cosmetics.db')
cursor = conn.cursor()

# New skincare product data from init_products.py
skincare_updates = [
    ("Rice Raw Pulp", "Vitamin rice serum for bright skin", 1499.00, "BIOAQUA", "skincare/01.png"),
    ("Refine Creams", "Retinol cream for wrinkle reduction", 1899.00, "Elate Cosmetics", "skincare/02.png"),
    ("Anua Peach", "pH-balanced cleanser for all skin types", 899.00, "K-Beauty", "skincare/03.png"),
    ("Sontutien Horp", "Deep hydration for plump skin", 1299.00, "Dun Sucrenin", "skincare/04.png"),
    ("Clarity Face Serum", "Nourishing oil for dry skin", 1099.00, "Sana Haus", "skincare/05.png"),
    ("Niacinamide Serum", "Detoxifying mask for deep cleansing", 799.00, "The Ordinay", "skincare/06.png"),
    ("Lavender Serum", "Balancing toner with rose extract", 699.00, "LavenderBeauty", "skincare/07.png"),
    ("Herbivore Jasmine", "Caffeine-infused eye cream", 999.00, "Sephora", "skincare/08.png"),
    ("Madagascar Centella Ampoule", "Broad-spectrum sun protection", 899.00, "Skin1004", "skincare/09.png"),
    ("Lisseur Bonne Mine", "Gentle scrub with natural beads", 749.00, "Embryolisse Artist", "skincare/10.png"),
]

# New nail polish product data from init_products.py
nailpolish_updates = [
    ("Oxygenated Nail Lacquer", "Classic pink with gel-like finish", 399.00, "Nailberry Oxygenated", "nailpolish/01.png"),
    ("Vernis Nail Polish", "Elegant nude for any occasion", 349.00, "Dior Nails", "nailpolish/02.png"),
    ("Yellow Nail Paint", "Luxurious gold metallic finish", 449.00, "Yellow Nails", "nailpolish/03.png"),
    ("Le Vernis Nail Color", "Vibrant purple for bold looks", 399.00, "Chanel", "nailpolish/04.png"),
    ("Natural Vibes", "Complete kit for perfect French tips", 599.00, "Inveray Luxuary", "nailpolish/05.png"),
]

print("=" * 80)
print("UPDATING SKINCARE PRODUCTS")
print("=" * 80)

# Update each skincare product
for name, description, price, brand, image_url in skincare_updates:
    cursor.execute('''
        UPDATE products 
        SET name = ?, description = ?, price = ?, brand = ?
        WHERE image_url = ? AND category = 'Skincare'
    ''', (name, description, price, brand, image_url))
    print(f"✓ Updated: {name}")

print("\n" + "=" * 80)
print("UPDATING NAIL POLISH PRODUCTS")
print("=" * 80)

# Update each nail polish product
for name, description, price, brand, image_url in nailpolish_updates:
    cursor.execute('''
        UPDATE products 
        SET name = ?, description = ?, price = ?, brand = ?
        WHERE image_url = ? AND category = 'Nail Polish'
    ''', (name, description, price, brand, image_url))
    print(f"✓ Updated: {name}")

conn.commit()
print("\n" + "=" * 80)
print("✅ Successfully updated 10 skincare + 5 nail polish products!")
print("=" * 80)

# Verify the updates
print("\n📋 SKINCARE PRODUCTS IN DATABASE:")
print("-" * 80)
cursor.execute("SELECT name, brand, price FROM products WHERE category = 'Skincare' ORDER BY image_url")
products = cursor.fetchall()
for i, product in enumerate(products, 1):
    print(f"{i}. {product[0]} ({product[1]}) - ₹{product[2]:.2f}")

print("\n💅 NAIL POLISH PRODUCTS IN DATABASE:")
print("-" * 80)
cursor.execute("SELECT name, brand, price FROM products WHERE category = 'Nail Polish' ORDER BY image_url")
products = cursor.fetchall()
for i, product in enumerate(products, 1):
    print(f"{i}. {product[0]} ({product[1]}) - ₹{product[2]:.2f}")

conn.close()
