import sqlite3
from app import init_db, DATABASE

# Initialize database
init_db()

# Connect to database
conn = sqlite3.connect(DATABASE)
cursor = conn.cursor()

# Check if products already exist
cursor.execute('SELECT COUNT(*) FROM products')
count = cursor.fetchone()[0]

if count > 0:
    print(f"Database already has {count} products. Skipping initialization.")
    conn.close()
    exit()

# Product data with 50+ products
products = [
    # Lipsticks (10 products)
    ("MAC Matte Lipstick", "Long-lasting matte lipstick with rich color payoff", 899.00, "Lipstick", "Ripened", "lipstick/01.png", 100, 4.8),
    ("Liquid Matte Lipstick", "Moisturizing lip cream with high shine finish", 749.00, "Lipstick", "Huda Beauty", "lipstick/02.png", 100, 4.6),
    ("Shaped Satin Lipstick", "Classic nude shade for everyday elegance", 699.00, "Lipstick", "Crystal Diamonds", "lipstick/03.png", 100, 4.7),
    ("Pop Lip Colour", "Lightweight lip tint with buildable color", 599.00, "Lipstick", "Clinique", "lipstick/04.png", 100, 4.5),
    ("Cosmetics Matte Lipstick", "Deep berry shade for dramatic looks", 850.00, "Lipstick", "Kylie Cosmetics", "lipstick/05.png", 100, 4.9),
    ("Red Liquid Lipstick", "Transfer-proof liquid lipstick in soft pink", 799.00, "Lipstick", "Glamour Pro", "lipstick/06.png", 100, 4.7),
    ("Love Me Lipstick", "Bold red shade for confident women", 899.00, "Lipstick", "MAC", "lipstick/07.png", 100, 4.8),
    ("Scarlet Rouge Lipstick", "Sophisticated mauve for office wear", 749.00, "Lipstick", "Tom Ford", "lipstick/08.png", 100, 4.6),
    ("Nude Pink Matte", "Rich plum shade with velvety texture", 850.00, "Lipstick", "Maybelline", "lipstick/09.png", 100, 4.8),
    ("Rouge Satin Lipstick", "Juicy peach gloss with vitamin E", 650.00, "Lipstick", "Gucci", "lipstick/10.png", 100, 4.5),
    
    # Foundations (8 products)
    ("Flawless Filter Foundation", "Full coverage foundation with SPF 30", 1299.00, "Foundation", "Charlotte Tilbury", "foundation/01.png", 100, 4.7),
    ("Airbrush Glow Foundation", "Hydrating foundation for radiant skin", 1199.00, "Foundation", "Charlotte Tilbury", "foundation/02.png", 100, 4.8),
    ("Radiant Creamy Foundation", "Oil-free matte finish foundation", 1399.00, "Foundation", "Nars", "foundation/03.png", 100, 4.6),
    ("Luminous Matte Foundation", "Lightweight buildable coverage", 999.00, "Foundation", "Huda Beauty", "foundation/04.png", 100, 4.7),
    ("Luminous Foundation", "High-definition finish for flawless look", 1499.00, "Foundation", "Giorgio", "foundation/05.png", 100, 4.9),
    ("Lauder Foundation", "Spray foundation for smooth application", 1599.00, "Foundation", "Estee", "foundation/06.png", 100, 4.8),
    ("Fluid Foundation", "All-in-one beauty balm with SPF 40", 899.00, "Foundation", "Face Light", "foundation/07.png", 100, 4.5),
    ("Beiges Water Foundation", "Convenient cushion compact foundation", 1099.00, "Foundation", "Chanel Les", "foundation/08.png", 100, 4.7),
    
    # Eyeshadow Palettes (8 products)
    ("Chorlotte Palette", "09 neutral shades for everyday looks", 1899.00, "Eyeshadow", "Charlotte Tilbury", "eyeshadow/01.png", 100, 4.9),
    ("Rose Palette", "12 dark shades for smokey eye perfection", 1699.00, "Eyeshadow", "Patrick Ta", "eyeshadow/02.png", 100, 4.8),
    ("Golden Hour Palette", "Warm orange and pink tones", 1599.00, "Eyeshadow", "Pretty Cool", "eyeshadow/03.png", 100, 4.7),
    ("Rom And Better Palette", "10 cool-toned shades for blue undertones", 1399.00, "Eyeshadow", "Rom And Better", "eyeshadow/04.png", 100, 4.6),
    ("Flawless Eye Filter Palette", "All shimmer shades for party looks", 1799.00, "Eyeshadow", "Star Aura", "eyeshadow/05.png", 100, 4.8),
    ("Nude Eyeshadow Palette", "18 matte shades for professional looks", 1999.00, "Eyeshadow", "Sephora India", "eyeshadow/06.png", 100, 4.9),
    ("Multi Eye Color Palette", "Purple and pink berry shades", 1599.00, "Eyeshadow", "Stylenanda", "eyeshadow/07.png", 100, 4.7),
    ("Rose QuartzPalette", "Warm golden and bronze tones", 1699.00, "Eyeshadow", "Sephora India", "eyeshadow/08.png", 100, 4.8),
    
    # Mascara (6 products)
    ("Dramalash Mascara", "Extreme volume with one coat", 799.00, "Mascara", "Laura Geller", "mascara/01.png", 100, 4.8),
    ("Temptation Mascara", "Lengthens and curls lashes all day", 749.00, "Mascara", "Maybelline", "mascara/02.png", 100, 4.7),
    ("Waterproof Mascara", "Smudge-proof formula for all-day wear", 899.00, "Mascara", "L Chear", "mascara/03.png", 100, 4.9),
    ("Volume Unico Mascara", "Subtle definition for natural beauty", 649.00, "Mascara", "Collistar", "mascara/04.png", 100, 4.5),
    ("Paradise Mascara", "Bold, dramatic lashes in seconds", 849.00, "Mascara", "L Oreal", "mascara/05.png", 100, 4.8),
    ("Audacious Mascara", "3D fiber technology for ultra volume", 999.00, "Mascara", "Nars", "mascara/06.png", 100, 4.7),
    
    # Blush (5 products)
    ("SUQQU Pure Color Blush", "Soft pink blush for natural flush", 899.00, "Blush", "SUQQU", "blush/01.png", 100, 4.7),
    ("Blush De Beaute", "Warm peach shade for healthy glow", 949.00, "Blush", "GUCCI", "blush/02.png", 100, 4.8),
    ("Cheeky Rose Blush", "Deep berry for dramatic cheeks", 799.00, "Blush", "Winky Lux", "blush/03.png", 100, 4.6),
    ("Glow Blush", "Vibrant coral for summer looks", 699.00, "Blush", "Dior Forever", "blush/04.png", 100, 4.7),
    ("L'Orchidee Blush", "Subtle shimmer with nude base", 849.00, "Blush", "L'Orchidee Coral", "blush/05.png", 100, 4.8),
    
    # Highlighters (5 products)
    ("Hills Amrezy Highlighter", "Champagne gold for radiant glow", 999.00, "Highlighter", "Anastasia Beverly Hills", "highlighter/01.png", 100, 4.9),
    ("Milk Beam Highlighter", "Ultra-fine shimmer for strobe effect", 1099.00, "Highlighter", "Holika", "highlighter/02.png", 100, 4.8),
    ("Meteorites Highlighter", "Soft rose gold for warm undertones", 949.00, "Highlighter", "Holographic Powder", "highlighter/03.png", 100, 4.7),
    ("Glow Seeker Highlighter", "Cool-toned silver highlighter", 999.00, "Highlighter", "Anastasia Beverly Hills", "highlighter/04.png", 100, 4.8),
    ("Revolution Glow Highlighter ", "Three shades in one palette", 1299.00, "Highlighter", "Splendour", "highlighter/05.png", 100, 4.9),
    
    # Skincare (10 products)
    ("Rice Raw Pulp", "Vitamin rice serum for bright skin", 1499.00, "Skincare", "BIOAQUA", "skincare/01.png", 100, 4.9),
    ("Refine Creams", "Retinol cream for wrinkle reduction", 1899.00, "Skincare", "Elate Cosmetics", "skincare/02.png", 100, 4.8),
    ("Anua Peach", "pH-balanced cleanser for all skin types", 899.00, "Skincare", "K-Beauty", "skincare/03.png", 100, 4.7),
    ("Sontutien Horp", "Deep hydration for plump skin", 1299.00, "Skincare", "Dun Sucrenin", "skincare/04.png", 100, 4.8),
    ("Clarity Face Serum", "Nourishing oil for dry skin", 1099.00, "Skincare", "Sana Haus", "skincare/05.png", 100, 4.7),
    ("Niacinamide Serum", "Detoxifying mask for deep cleansing", 799.00, "Skincare", "The Ordinay", "skincare/06.png", 100, 4.6),
    ("Lavender Serum", "Balancing toner with rose extract", 699.00, "Skincare", "LavenderBeauty", "skincare/07.png", 100, 4.7),
    ("Herbivore Jasmine", "Caffeine-infused eye cream", 999.00, "Skincare", "Sephora", "skincare/08.png", 100, 4.8),
    ("Madagascar Centella Ampoule", "Broad-spectrum sun protection", 899.00, "Skincare", "Skin1004", "skincare/09.png", 100, 4.9),
    ("Lisseur Bonne Mine", "Gentle scrub with natural beads", 749.00, "Skincare", "Embryolisse Artist", "skincare/10.png", 100, 4.6),
    
    # Nail Polish (5 products)
    ("Oxygenated Nail Lacquer", "Classic pink with gel-like finish", 399.00, "Nail Polish", "Nailberry Oxygenated", "nailpolish/01.png", 100, 4.7),
    ("Vernis Nail Polish", "Elegant nude for any occasion", 349.00, "Nail Polish", "Dior Nails", "nailpolish/02.png", 100, 4.6),
    ("Yellow Nail Paint", "Luxurious gold metallic finish", 449.00, "Nail Polish", "Yellow Nails", "nailpolish/03.png", 100, 4.8),
    ("Le Vernis Nail Color", "Vibrant purple for bold looks", 399.00, "Nail Polish", "Chanel", "nailpolish/04.png", 100, 4.7),
    ("Natural Vibes", "Complete kit for perfect French tips", 599.00, "Nail Polish", "Inveray Luxuary", "nailpolish/05.png", 100, 4.8),
]

# Insert products
cursor.executemany('''
    INSERT INTO products (name, description, price, category, brand, image_url, stock, rating)
    VALUES (?, ?, ?, ?, ?, ?, ?, ?)
''', products)

conn.commit()
print(f"Successfully added {len(products)} products to the database!")

conn.close()
