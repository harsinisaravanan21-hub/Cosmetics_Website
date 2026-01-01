// JavaScript for Luxe Cosmetics Website

// Auto-hide flash messages after 5 seconds
document.addEventListener('DOMContentLoaded', function() {
    const flashMessages = document.querySelectorAll('.flash');
    
    flashMessages.forEach(function(flash) {
        setTimeout(function() {
            flash.style.transition = 'opacity 0.5s, transform 0.5s';
            flash.style.opacity = '0';
            flash.style.transform = 'translateX(400px)';
            
            setTimeout(function() {
                flash.remove();
            }, 500);
        }, 5000);
    });
});

// Smooth scroll for anchor links
document.querySelectorAll('a[href^="#"]').forEach(anchor => {
    anchor.addEventListener('click', function (e) {
        const target = document.querySelector(this.getAttribute('href'));
        if (target) {
            e.preventDefault();
            target.scrollIntoView({
                behavior: 'smooth',
                block: 'start'
            });
        }
    });
});

// Add to cart animation
document.querySelectorAll('.add-to-cart-form').forEach(form => {
    form.addEventListener('submit', function(e) {
        const button = this.querySelector('.btn-add-cart');
        if (button) {
            button.innerHTML = '<i class="fas fa-check"></i> Added!';
            button.style.background = 'linear-gradient(135deg, #4CAF50 0%, #45a049 100%)';
            
            setTimeout(() => {
                button.innerHTML = '<i class="fas fa-shopping-cart"></i> Add to Cart';
                button.style.background = '';
            }, 2000);
        }
    });
});

// Product image zoom on hover
const productImages = document.querySelectorAll('.product-detail-image img');
productImages.forEach(img => {
    img.addEventListener('mousemove', function(e) {
        const rect = this.getBoundingClientRect();
        const x = e.clientX - rect.left;
        const y = e.clientY - rect.top;
        
        const xPercent = (x / rect.width) * 100;
        const yPercent = (y / rect.height) * 100;
        
        this.style.transformOrigin = `${xPercent}% ${yPercent}%`;
    });
    
    img.addEventListener('mouseleave', function() {
        this.style.transformOrigin = 'center';
    });
});

// Form validation enhancement
const forms = document.querySelectorAll('form');
forms.forEach(form => {
    form.addEventListener('submit', function(e) {
        const requiredFields = this.querySelectorAll('[required]');
        let isValid = true;
        
        requiredFields.forEach(field => {
            if (!field.value.trim()) {
                isValid = false;
                field.style.borderColor = '#f44336';
                
                setTimeout(() => {
                    field.style.borderColor = '';
                }, 2000);
            }
        });
        
        if (!isValid) {
            e.preventDefault();
        }
    });
});

// Password strength indicator
const passwordInputs = document.querySelectorAll('input[type="password"]');
passwordInputs.forEach(input => {
    if (input.name === 'password' && input.form.querySelector('input[name="confirm_password"]')) {
        input.addEventListener('input', function() {
            const strength = calculatePasswordStrength(this.value);
            updatePasswordStrengthUI(this, strength);
        });
    }
});

function calculatePasswordStrength(password) {
    let strength = 0;
    
    if (password.length >= 6) strength += 1;
    if (password.length >= 10) strength += 1;
    if (/[a-z]/.test(password) && /[A-Z]/.test(password)) strength += 1;
    if (/\d/.test(password)) strength += 1;
    if (/[^a-zA-Z\d]/.test(password)) strength += 1;
    
    return strength;
}

function updatePasswordStrengthUI(input, strength) {
    let indicator = input.parentElement.querySelector('.password-strength');
    
    if (!indicator) {
        indicator = document.createElement('div');
        indicator.className = 'password-strength';
        input.parentElement.appendChild(indicator);
    }
    
    const strengthLevels = ['Very Weak', 'Weak', 'Fair', 'Good', 'Strong'];
    const colors = ['#f44336', '#ff9800', '#FFC107', '#8BC34A', '#4CAF50'];
    
    if (input.value.length > 0) {
        indicator.textContent = strengthLevels[strength - 1] || 'Very Weak';
        indicator.style.color = colors[strength - 1] || colors[0];
        indicator.style.marginTop = '0.5rem';
        indicator.style.fontSize = '0.85rem';
        indicator.style.fontWeight = '600';
    } else {
        indicator.textContent = '';
    }
}

// Wishlist toggle functionality
const wishlistButtons = document.querySelectorAll('.btn-wishlist');
wishlistButtons.forEach(button => {
    button.addEventListener('click', function() {
        const icon = this.querySelector('i');
        
        if (icon.classList.contains('far')) {
            icon.classList.remove('far');
            icon.classList.add('fas');
            this.style.background = 'linear-gradient(135deg, #ff4081 0%, #ff6e9f 100%)';
            this.style.color = 'white';
            
            // Show notification
            showNotification('Added to wishlist!', 'success');
        } else {
            icon.classList.remove('fas');
            icon.classList.add('far');
            this.style.background = '';
            this.style.color = '';
            
            showNotification('Removed from wishlist', 'info');
        }
    });
});

// Show notification function
function showNotification(message, type) {
    const flashContainer = document.querySelector('.flash-container') || createFlashContainer();
    
    const flash = document.createElement('div');
    flash.className = `flash flash-${type}`;
    flash.innerHTML = `
        <span>${message}</span>
        <button class="flash-close" onclick="this.parentElement.remove()">×</button>
    `;
    
    flashContainer.appendChild(flash);
    
    setTimeout(() => {
        flash.style.transition = 'opacity 0.5s, transform 0.5s';
        flash.style.opacity = '0';
        flash.style.transform = 'translateX(400px)';
        
        setTimeout(() => {
            flash.remove();
        }, 500);
    }, 3000);
}

function createFlashContainer() {
    const container = document.createElement('div');
    container.className = 'flash-container';
    document.body.appendChild(container);
    return container;
}

// Newsletter form submission
const newsletterForm = document.querySelector('.newsletter-form');
if (newsletterForm) {
    newsletterForm.addEventListener('submit', function(e) {
        e.preventDefault();
        
        const email = this.querySelector('input[type="email"]').value;
        
        if (email) {
            showNotification('Thank you for subscribing!', 'success');
            this.reset();
        }
    });
}

// Add scroll animation for product cards
const observerOptions = {
    threshold: 0.1,
    rootMargin: '0px 0px -50px 0px'
};

const observer = new IntersectionObserver(function(entries) {
    entries.forEach(entry => {
        if (entry.isIntersecting) {
            entry.target.style.opacity = '1';
            entry.target.style.transform = 'translateY(0)';
        }
    });
}, observerOptions);

// Apply animation to product cards
document.addEventListener('DOMContentLoaded', function() {
    const productCards = document.querySelectorAll('.product-card');
    
    productCards.forEach((card, index) => {
        card.style.opacity = '0';
        card.style.transform = 'translateY(30px)';
        card.style.transition = `all 0.5s ease ${index * 0.1}s`;
        
        observer.observe(card);
    });
});

// Search functionality enhancement
const searchInput = document.querySelector('.search-box input');
if (searchInput) {
    searchInput.addEventListener('input', function() {
        // You can add instant search functionality here if needed
        // For now, it will work with form submission
    });
}

// Mobile menu toggle (for responsive design)
function createMobileMenu() {
    const navbar = document.querySelector('.navbar .container');
    const navLinks = document.querySelector('.nav-links');
    
    if (window.innerWidth <= 768 && !document.querySelector('.mobile-menu-toggle')) {
        const toggle = document.createElement('button');
        toggle.className = 'mobile-menu-toggle';
        toggle.innerHTML = '<i class="fas fa-bars"></i>';
        toggle.style.cssText = `
            background: none;
            border: none;
            font-size: 1.5rem;
            color: var(--deep-purple);
            cursor: pointer;
            display: none;
        `;
        
        navbar.insertBefore(toggle, navLinks);
        
        toggle.addEventListener('click', function() {
            navLinks.classList.toggle('active');
        });
    }
}

// Call on load and resize
window.addEventListener('load', createMobileMenu);
window.addEventListener('resize', createMobileMenu);

// Add loading animation
window.addEventListener('load', function() {
    document.body.style.opacity = '0';
    setTimeout(() => {
        document.body.style.transition = 'opacity 0.5s';
        document.body.style.opacity = '1';
    }, 100);
});

// Cart quantity update with debounce
let quantityTimeout;
const quantityInputs = document.querySelectorAll('.quantity-input input[type="number"]');

quantityInputs.forEach(input => {
    input.addEventListener('change', function() {
        clearTimeout(quantityTimeout);
        
        quantityTimeout = setTimeout(() => {
            // Form will auto-submit due to onchange in HTML
            showNotification('Cart updated', 'info');
        }, 300);
    });
});

// Product filter animation
const categoryPills = document.querySelectorAll('.category-pill');
categoryPills.forEach(pill => {
    pill.addEventListener('click', function(e) {
        // Add loading animation
        document.querySelector('.products-grid').style.opacity = '0.5';
        
        setTimeout(() => {
            document.querySelector('.products-grid').style.opacity = '1';
        }, 300);
    });
});

// Back to top button
function createBackToTopButton() {
    const button = document.createElement('button');
    button.className = 'back-to-top';
    button.innerHTML = '<i class="fas fa-arrow-up"></i>';
    button.style.cssText = `
        position: fixed;
        bottom: 30px;
        right: 30px;
        width: 50px;
        height: 50px;
        background: linear-gradient(135deg, var(--purple) 0%, var(--golden) 100%);
        color: white;
        border: none;
        border-radius: 50%;
        font-size: 1.2rem;
        cursor: pointer;
        opacity: 0;
        visibility: hidden;
        transition: all 0.3s;
        z-index: 1000;
        box-shadow: 0 4px 15px var(--shadow);
    `;
    
    document.body.appendChild(button);
    
    window.addEventListener('scroll', function() {
        if (window.pageYOffset > 300) {
            button.style.opacity = '1';
            button.style.visibility = 'visible';
        } else {
            button.style.opacity = '0';
            button.style.visibility = 'hidden';
        }
    });
    
    button.addEventListener('click', function() {
        window.scrollTo({
            top: 0,
            behavior: 'smooth'
        });
    });
}

// Create back to top button on load
window.addEventListener('load', createBackToTopButton);

    });
});

console.log('Luxeora Cosmetics - Website loaded successfully! ✨');
