import os

# Check if blush images exist
blush_folder = r"c:\Users\Harshini S\Desktop\COSMETICS\static\images\cosmetic_images\blush"

print("Checking blush folder images:")
print("=" * 60)

for i in range(1, 6):
    image_name = f"{i:02d}.png"
    image_path = os.path.join(blush_folder, image_name)
    exists = os.path.exists(image_path)
    size = os.path.getsize(image_path) if exists else 0
    
    print(f"{image_name}: {'✓ EXISTS' if exists else '✗ MISSING'} - {size:,} bytes")

print("=" * 60)

# Show the URL that should be used in templates
print("\nTemplate should use:")
print("url_for('static', filename='images/cosmetic_images/' + product.image_url)")
print("\nFor blush products, this becomes:")
print("url_for('static', filename='images/cosmetic_images/blush/01.png')")
print("\nWhich resolves to:")
print("/static/images/cosmetic_images/blush/01.png")
