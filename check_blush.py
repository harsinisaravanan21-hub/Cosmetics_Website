import sqlite3

conn = sqlite3.connect('cosmetics.db')
cursor = conn.cursor()

# Check blush products in database
cursor.execute("SELECT name, image_url, category FROM products WHERE category = 'Blush'")
products = cursor.fetchall()

print("Blush products in database:")
print("-" * 80)
for product in products:
    print(f"Name: {product[0]}")
    print(f"Image URL: {product[1]}")
    print(f"Category: {product[2]}")
    print("-" * 80)

conn.close()
