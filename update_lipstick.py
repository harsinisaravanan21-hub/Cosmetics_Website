import sqlite3

# Connect to database
conn = sqlite3.connect('cosmetics.db')
cursor = conn.cursor()

# New lipstick product data from init_products.py
lipstick_updates = [
    ("MAC Matte Lipstick", "Long-lasting matte lipstick with rich color payoff", 899.00, "Ripened", "lipstick/01.png"),
    ("Liquid Matte Lipstick", "Moisturizing lip cream with high shine finish", 749.00, "Huda Beauty", "lipstick/02.png"),
    ("Shaped Satin Lipstick", "Classic nude shade for everyday elegance", 699.00, "Crystal Diamonds", "lipstick/03.png"),
    ("Pop Lip Colour", "Lightweight lip tint with buildable color", 599.00, "Clinique", "lipstick/04.png"),
    ("Cosmetics Matte Lipstick", "Deep berry shade for dramatic looks", 850.00, "Kylie Cosmetics", "lipstick/05.png"),
    ("Red Liquid Lipstick", "Transfer-proof liquid lipstick in soft pink", 799.00, "Glamour Pro", "lipstick/06.png"),
    ("Love Me Lipstick", "Bold red shade for confident women", 899.00, "MAC", "lipstick/07.png"),
    ("Scarlet Rouge Lipstick", "Sophisticated mauve for office wear", 749.00, "Tom Ford", "lipstick/08.png"),
    ("Nude Pink Matte", "Rich plum shade with velvety texture", 850.00, "Maybelline", "lipstick/09.png"),
    ("Rouge Satin Lipstick", "Juicy peach gloss with vitamin E", 650.00, "Gucci", "lipstick/10.png"),
]

print("=" * 80)
print("UPDATING LIPSTICK PRODUCTS")
print("=" * 80)

# Update each lipstick product
for name, description, price, brand, image_url in lipstick_updates:
    cursor.execute('''
        UPDATE products 
        SET name = ?, description = ?, price = ?, brand = ?
        WHERE image_url = ? AND category = 'Lipstick'
    ''', (name, description, price, brand, image_url))
    print(f"✓ Updated: {name}")

conn.commit()
print("\n" + "=" * 80)
print("✅ Successfully updated all 10 lipstick products!")
print("=" * 80)

# Verify the updates
print("\n💋 LIPSTICK PRODUCTS IN DATABASE:")
print("-" * 80)
cursor.execute("SELECT name, brand, price FROM products WHERE category = 'Lipstick' ORDER BY image_url")
products = cursor.fetchall()
for i, product in enumerate(products, 1):
    print(f"{i}. {product[0]} ({product[1]}) - ₹{product[2]:.2f}")

conn.close()
