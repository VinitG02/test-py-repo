from django.core.management.base import BaseCommand
from store.models import Category, Product
from django.utils.text import slugify


class Command(BaseCommand):
    help = 'Seed the database with sample categories and products'

    def handle(self, *args, **kwargs):
        self.stdout.write('🌱 Seeding database...')

        # Categories
        categories_data = [
            ('Electronics', 'electronics', 'bi-cpu'),
            ('Fashion', 'fashion', 'bi-bag-heart'),
            ('Home & Living', 'home', 'bi-house-heart'),
            ('Books', 'books', 'bi-book'),
            ('Sports', 'sports', 'bi-trophy'),
            ('Toys & Games', 'toys', 'bi-controller'),
            ('Beauty', 'beauty', 'bi-stars'),
            ('Vehicles', 'vehicles', 'bi-car-front'),
        ]

        cats = {}
        for name, slug, icon in categories_data:
            cat, _ = Category.objects.get_or_create(slug=slug, defaults={'name': name, 'icon': icon})
            cats[slug] = cat
            self.stdout.write(f'  ✓ Category: {name}')

        # Products
        products_data = [
            ('iPhone 15 Pro Max 256GB', 'electronics', 134999, 159999, 'The latest iPhone with titanium design, A17 Pro chip, and a 48MP main camera system.', True, 8),
            ('Samsung Galaxy S24 Ultra', 'electronics', 109999, 129999, 'AI-powered phone with built-in S Pen, 200MP camera, and Snapdragon 8 Gen 3.', True, 12),
            ('Sony WH-1000XM5 Headphones', 'electronics', 24999, 34999, 'Industry-leading noise cancellation with 30 hours battery and multipoint connection.', True, 20),
            ('MacBook Air M3 13"', 'electronics', 114900, 134900, 'Supercharged by M3 chip, up to 18 hours battery, and a stunning Liquid Retina display.', True, 5),
            ('iPad Pro 11" M4', 'electronics', 99900, 119900, 'Ultra-thin, most advanced display ever on an iPad, powered by Apple M4 chip.', False, 7),
            ('Boat Airdopes 141', 'electronics', 999, 2999, 'Bluetooth v5.0, 42H total playtime, ENx tech for voice calls.', False, 50),
            ('Levis 511 Slim Jeans', 'fashion', 3499, 4999, 'Classic Levis slim fit jeans in dark wash denim. Comfortable and stylish.', True, 30),
            ('Nike Air Force 1 White', 'fashion', 8995, 9995, 'Iconic Nike Air Force 1 in classic white leather. Timeless street style.', True, 15),
            ('Adidas Ultraboost 22', 'fashion', 14999, 17999, 'Energy-returning cushioning and a snug Primeknit+ upper for ultimate comfort.', True, 18),
            ('Allen Solly Formal Shirt', 'fashion', 1499, 2499, 'Premium cotton formal shirt with a tailored fit. Perfect for office wear.', False, 40),
            ('Levi\'s Women Hoodie', 'fashion', 2999, 4999, 'Soft cotton blend hoodie with kangaroo pocket. Great for casual outings.', False, 25),
            ('Philips Air Fryer HD9200', 'home', 6499, 9999, '4.1L capacity, rapid hot air technology, 90% less fat. Perfect for healthy cooking.', True, 10),
            ('IKEA KALLAX Shelf Unit', 'home', 8999, 12999, 'Versatile shelf unit, great for books and decorations. Easy to assemble.', False, 8),
            ('Prestige Induction Cooktop', 'home', 2199, 3499, '2000W induction cooktop with 7 preset menus and auto-off safety.', False, 20),
            ('Bombay Dyeing Bedsheet Set', 'home', 1299, 2199, 'King size 100% cotton bedsheet with 2 pillow covers. Soft and durable.', False, 35),
            ('Atomic Habits - James Clear', 'books', 299, 599, 'The #1 New York Times bestseller on building good habits and breaking bad ones.', True, 100),
            ('Rich Dad Poor Dad', 'books', 199, 449, 'Robert Kiyosaki\'s classic book about financial literacy and wealth building.', False, 80),
            ('Zero to One - Peter Thiel', 'books', 349, 599, 'Notes on startups, or how to build the future. A must-read for entrepreneurs.', False, 60),
            ('Yonex Badminton Racket', 'sports', 2499, 3999, 'Lightweight graphite frame, ideal for intermediate to advanced players.', True, 20),
            ('Nivia Football', 'sports', 899, 1499, 'Size 5 PU leather football, suitable for all weather conditions.', False, 30),
            ('Funskool Monopoly', 'toys', 799, 1299, 'Classic Monopoly board game for family fun. Ages 8 and above, 2-6 players.', False, 25),
            ('LEGO Technic Car 42143', 'toys', 12999, 16999, 'LEGO Technic Ferrari Daytona SP3. 3778 pieces, highly detailed set.', True, 5),
            ('Lakme Absolute Foundation', 'beauty', 699, 999, 'SPF 35 long-wear foundation with 12H moisture lock formula.', False, 40),
            ('The Ordinary Niacinamide 10%', 'beauty', 599, 899, 'High-strength vitamin and mineral blemish formula for all skin types.', True, 55),
        ]

        for name, cat_slug, price, orig_price, desc, featured, stock in products_data:
            Product.objects.get_or_create(
                name=name,
                defaults={
                    'category': cats.get(cat_slug),
                    'price': price,
                    'original_price': orig_price,
                    'description': desc,
                    'is_featured': featured,
                    'stock': stock,
                }
            )
            self.stdout.write(f'  ✓ Product: {name}')

        self.stdout.write(self.style.SUCCESS('\n✅ Database seeded successfully!'))
        self.stdout.write(self.style.SUCCESS(f'   {Category.objects.count()} categories, {Product.objects.count()} products created.'))
        self.stdout.write('\n📌 Next steps:')
        self.stdout.write('   1. python manage.py createsuperuser')
        self.stdout.write('   2. python manage.py runserver')
        self.stdout.write('   3. Visit http://127.0.0.1:8000/')
