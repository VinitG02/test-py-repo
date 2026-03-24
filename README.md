# BazaarX — Modern Django E-Commerce Marketplace

A fully-featured e-commerce website built with Python Django, Bootstrap 5, and Razorpay payment integration.

## 🚀 Quick Start

### 1. Install Dependencies
```bash
pip install -r requirements.txt
```

### 2. Setup Database
```bash
python manage.py makemigrations
python manage.py migrate
```

### 3. Seed Sample Data (Categories + 24 Products)
```bash
python manage.py seed_data
```

### 4. Create Admin User
```bash
python manage.py createsuperuser
```

### 5. Run Server
```bash
python manage.py runserver
```

Visit: **http://127.0.0.1:8000/**

---

## 🔑 Razorpay Configuration

Open `ecommerce_site/settings.py` and replace:
```python
RAZORPAY_KEY_ID = 'rzp_test_YourKeyHere'
RAZORPAY_KEY_SECRET = 'YourSecretHere'
```

Get your test keys from: https://dashboard.razorpay.com/app/keys

---

## 📁 Project Structure
```
ecommerce_site/
├── manage.py
├── requirements.txt
├── ecommerce_site/
│   ├── settings.py
│   ├── urls.py
│   └── wsgi.py
├── store/
│   ├── models.py          # Category, Product, Cart, Order
│   ├── views.py           # All views
│   ├── urls.py            # URL routes
│   ├── admin.py           # Admin config
│   ├── forms.py           # Registration form
│   ├── context_processors.py
│   └── management/commands/seed_data.py
├── templates/
│   ├── base.html          # Base template with navbar/footer
│   ├── home.html          # Homepage with hero slider
│   ├── shop.html          # Product listing + filters
│   ├── product_detail.html
│   ├── cart.html
│   ├── checkout.html      # Razorpay checkout
│   ├── login.html
│   ├── register.html
│   ├── my_orders.html
│   └── ...
├── static/
│   ├── css/style.css      # Full custom CSS
│   └── js/script.js       # Cart & Razorpay JS
└── media/
    └── product_images/
```

---

## 🌐 URL Routes

| URL | View |
|-----|------|
| `/` | Homepage |
| `/shop/` | All products + filter/search |
| `/product/<id>/` | Product detail |
| `/cart/` | Shopping cart |
| `/checkout/` | Checkout + Razorpay |
| `/my-orders/` | Order history |
| `/login/` | Sign in |
| `/register/` | Create account |
| `/logout/` | Sign out |
| `/admin/` | Django admin panel |

---

## ✨ Features

- 🎨 **Dark premium UI** — Modern marketplace design (OLX/Amazon style)
- 🎠 **Hero carousel** — 3-slide animated banner
- 🔍 **Search & filters** — Search by name, filter by category/price/sort
- 🛒 **Cart system** — Add, remove, update quantity
- 💳 **Razorpay payment** — Full payment gateway integration
- 👤 **Authentication** — Register, login, logout
- 📦 **Order management** — Order history with status tracking
- 🖼️ **Image upload** — Product images via Django media
- ⚡ **Admin panel** — Full CRUD for products, categories, orders
- 📱 **Responsive** — Mobile-first Bootstrap 5 design

---

## 🛠️ Admin Panel

Access at `/admin/` with your superuser credentials.

You can:
- Add/edit/delete products with images
- Manage categories
- View and update orders
- Manage users

---

## 📦 Tech Stack

- **Backend**: Django 4.2
- **Frontend**: Bootstrap 5, Custom CSS/JS
- **Database**: SQLite (default)
- **Payments**: Razorpay
- **Fonts**: Syne (headings) + DM Sans (body)
- **Icons**: Bootstrap Icons
