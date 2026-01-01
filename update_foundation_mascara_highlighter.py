import sqlite3

# Connect to database
conn = sqlite3.connect('cosmetics.db')
cursor = conn.cursor()

# New foundation product data from init_products.py
foundation_updates = [
    ("Flawless Filter Foundation", "Full coverage foundation with SPF 30", 1299.00, "Charlotte Tilbury", "foundation/01.png"),
    ("Airbrush Glow Foundation", "Hydrating foundation for radiant skin", 1199.00, "Charlotte Tilbury", "foundation/02.png"),
    ("Radiant Creamy Foundation", "Oil-free matte finish foundation", 1399.00, "Nars", "foundation/03.png"),
    ("Luminous Matte Foundation", "Lightweight buildable coverage", 999.00, "Huda Beauty", "foundation/04.png"),
    ("Luminous Foundation", "High-definition finish for flawless look", 1499.00, "Giorgio", "foundation/05.png"),
    ("Lauder Foundation", "Spray foundation for smooth application", 1599.00, "Estee", "foundation/06.png"),
    ("Fluid Foundation", "All-in-one beauty balm with SPF 40", 899.00, "Face Light", "foundation/07.png"),
    ("Beiges Water Foundation", "Convenient cushion compact foundation", 1099.00, "Chanel Les", "foundation/08.png"),
]

# New mascara product data from init_products.py
mascara_updates = [
    ("Dramalash Mascara", "Extreme volume with one coat", 799.00, "Laura Geller", "mascara/01.png"),
    ("Temptation Mascara", "Lengthens and curls lashes all day", 749.00, "Maybelline", "mascara/02.png"),
    ("Waterproof Mascara", "Smudge-proof formula for all-day wear", 899.00, "L Chear", "mascara/03.png"),
    ("Volume Unico Mascara", "Subtle definition for natural beauty", 649.00, "Collistar", "mascara/04.png"),
    ("Paradise Mascara", "Bold, dramatic lashes in seconds", 849.00, "L Oreal", "mascara/05.png"),
    ("Audacious Mascara", "3D fiber technology for ultra volume", 999.00, "Nars", "mascara/06.png"),
]

# New highlighter product data from init_products.py
highlighter_updates = [
    ("Hills Amrezy Highlighter", "Champagne gold for radiant glow", 999.00, "Anastasia Beverly Hills", "highlighter/01.png"),
    ("Milk Beam Highlighter", "Ultra-fine shimmer for strobe effect", 1099.00, "Holika", "highlighter/02.png"),
    ("Meteorites Highlighter", "Soft rose gold for warm undertones", 949.00, "Holographic Powder", "highlighter/03.png"),
    ("Glow Seeker Highlighter", "Cool-toned silver highlighter", 999.00, "Anastasia Beverly Hills", "highlighter/04.png"),
    ("Revolution Glow Highlighter ", "Three shades in one palette", 1299.00, "Splendour", "highlighter/05.png"),
]

print("=" * 80)
print("UPDATING FOUNDATION PRODUCTS")
print("=" * 80)

# Update each foundation product
for name, description, price, brand, image_url in foundation_updates:
    cursor.execute('''
        UPDATE products 
        SET name = ?, description = ?, price = ?, brand = ?
        WHERE image_url = ? AND category = 'Foundation'
    ''', (name, description, price, brand, image_url))
    print(f"✓ Updated: {name}")

print("\n" + "=" * 80)
print("UPDATING MASCARA PRODUCTS")
print("=" * 80)

# Update each mascara product
for name, description, price, brand, image_url in mascara_updates:
    cursor.execute('''
        UPDATE products 
        SET name = ?, description = ?, price = ?, brand = ?
        WHERE image_url = ? AND category = 'Mascara'
    ''', (name, description, price, brand, image_url))
    print(f"✓ Updated: {name}")

print("\n" + "=" * 80)
print("UPDATING HIGHLIGHTER PRODUCTS")
print("=" * 80)

# Update each highlighter product
for name, description, price, brand, image_url in highlighter_updates:
    cursor.execute('''
        UPDATE products 
        SET name = ?, description = ?, price = ?, brand = ?
        WHERE image_url = ? AND category = 'Highlighter'
    ''', (name, description, price, brand, image_url))
    print(f"✓ Updated: {name}")

conn.commit()
print("\n" + "=" * 80)
print("✅ Successfully updated 8 foundations + 6 mascaras + 5 highlighters!")
print("=" * 80)

# Verify the updates
print("\n💄 FOUNDATION PRODUCTS:")
print("-" * 80)
cursor.execute("SELECT name, brand, price FROM products WHERE category = 'Foundation' ORDER BY image_url")
products = cursor.fetchall()
for i, product in enumerate(products, 1):
    print(f"{i}. {product[0]} ({product[1]}) - ₹{product[2]:.2f}")

print("\n👀 MASCARA PRODUCTS:")
print("-" * 80)
cursor.execute("SELECT name, brand, price FROM products WHERE category = 'Mascara' ORDER BY image_url")
products = cursor.fetchall()
for i, product in enumerate(products, 1):
    print(f"{i}. {product[0]} ({product[1]}) - ₹{product[2]:.2f}")

print("\n✨ HIGHLIGHTER PRODUCTS:")
print("-" * 80)
cursor.execute("SELECT name, brand, price FROM products WHERE category = 'Highlighter' ORDER BY image_url")
products = cursor.fetchall()
for i, product in enumerate(products, 1):
    print(f"{i}. {product[0]} ({product[1]}) - ₹{product[2]:.2f}")

conn.close()
