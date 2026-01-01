# Luxeora Cosmetics - E-Commerce Website

A luxury cosmetics e-commerce website built with Flask (Python) backend and modern frontend design.

## Features

- 🛍️ **Product Catalog**: Browse 50+ cosmetic products with beautiful images
- 🔐 **User Authentication**: Secure registration and login system
- 🛒 **Shopping Cart**: Add products, update quantities, and manage your cart
- 📦 **Order Management**: Place orders and track order history
- 👤 **User Profile**: Manage your account information
- 🎨 **Luxury Design**: Beautiful UI with baby pink, purple, golden, and lavender theme
- 📱 **Responsive**: Works on desktop, tablet, and mobile devices
- 🔍 **Search & Filter**: Find products by category, name, or brand
- ⭐ **Product Ratings**: See product ratings and reviews

## Technology Stack

### Backend
- **Flask** - Python web framework
- **SQLite** - Database for storing users, products, orders
- **Python 3.x** - Programming language

### Frontend
- **HTML5** - Structure
- **CSS3** - Styling with custom luxury theme
- **JavaScript** - Interactivity and animations
- **Font Awesome** - Icons
- **Google Fonts** - Typography (Playfair Display & Poppins)

## Installation & Setup

### Prerequisites
- Python 3.7 or higher
- pip (Python package installer)

### Steps

1. **Navigate to the project directory**
   ```
   cd "C:\Users\Harshini S\Desktop\COSMETICS"
   ```

2. **Install required Python packages**
   ```
   pip install -r requirements.txt
   ```

3. **Initialize the database and add products**
   ```
   python init_products.py
   ```

4. **Run the Flask application**
   ```
   python app.py
   ```

5. **Open your browser and visit**
   ```
   http://localhost:5000
   ```

## Database Schema

### Tables
- **users** - User account information
- **products** - Product catalog (50+ items)
- **cart** - Shopping cart items
- **orders** - Order history
- **order_items** - Individual items in orders

## Project Structure

```
COSMETICS/
├── app.py                  # Flask application main file
├── init_products.py        # Database initialization script
├── requirements.txt        # Python dependencies
├── cosmetics.db           # SQLite database (auto-created)
├── static/
│   ├── css/
│   │   └── styles.css     # Custom luxury styling
│   ├── js/
│   │   └── script.js      # JavaScript functionality
│   └── images/            # Product images
└── templates/
    ├── base.html          # Base template with navigation
    ├── index.html         # Home page with products
    ├── login.html         # User login
    ├── register.html      # User registration
    ├── product_detail.html # Product details
    ├── cart.html          # Shopping cart
    ├── checkout.html      # Checkout page
    ├── orders.html        # Order history
    └── profile.html       # User profile
```

## Features Detail

### Product Categories
- Lipstick (10 products)
- Foundation (8 products)
- Eyeshadow (8 products)
- Mascara (6 products)
- Blush (5 products)
- Highlighter (5 products)
- Skincare (10 products)
- Nail Polish (5 products)

### Color Scheme
- **Baby Pink**: #FFD6E8
- **Lavender**: #E6E6FA
- **Purple**: #C8B6D8
- **Golden**: #D4AF37
- **Rose Gold**: #E8C4D4

## Usage

1. **Register/Login**: Create an account or login to access shopping features
2. **Browse Products**: Explore products by category or use the search
3. **Add to Cart**: Click "Add to Cart" on products you like
4. **Manage Cart**: Update quantities or remove items
5. **Checkout**: Enter shipping address and place your order
6. **View Orders**: Check your order history in the Orders page
7. **Update Profile**: Manage your account information

## Default Features

- Free shipping on orders over ₹999
- 18% GST included in pricing
- Multiple payment methods (COD, Card, UPI)
- Secure user authentication with hashed passwords
- Responsive design for all devices

## Security

- Passwords are hashed using SHA256
- Session-based authentication
- SQL injection prevention
- CSRF protection (Flask built-in)

## Future Enhancements

- Payment gateway integration
- Product reviews and ratings
- Wishlist functionality
- Email notifications
- Admin panel
- Product inventory management
- Order tracking
- Discount codes and coupons

## Support

For any issues or questions, please contact support.

## License

This project is created for educational purposes.

---

**Enjoy shopping at Luxeora Cosmetics! ✨💄**
