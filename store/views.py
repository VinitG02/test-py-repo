from django.shortcuts import render, get_object_or_404, redirect
from django.contrib.auth import login, logout, authenticate
from django.contrib.auth.decorators import login_required
from django.contrib.auth.models import User
from django.contrib import messages
from django.http import JsonResponse
from django.conf import settings
from django.views.decorators.csrf import csrf_exempt
from django.db.models import Q
import json
import time as time_module

def import_time():
    return int(time_module.time())

from .models import Category, Product, Cart, Order, OrderItem
from .forms import UserRegistrationForm, UserLoginForm


def home(request):
    featured_products = Product.objects.filter(is_featured=True, stock__gt=0)[:8]
    latest_products = Product.objects.filter(stock__gt=0).order_by('-created_at')[:8]
    categories = Category.objects.all()
    banners = [
        {
            'title': 'Mega Sale — Up to 70% Off',
            'subtitle': 'Shop the latest deals on electronics, fashion & more',
            'btn': 'Shop Now',
            'bg': 'linear-gradient(135deg, #0f2027, #203a43, #2c5364)',
            'accent': '#00d4ff',
        },
        {
            'title': 'New Arrivals This Week',
            'subtitle': 'Fresh picks added daily — don\'t miss out',
            'btn': 'Explore Now',
            'bg': 'linear-gradient(135deg, #1a1a2e, #16213e, #0f3460)',
            'accent': '#e94560',
        },
        {
            'title': 'Sell Anything, Buy Everything',
            'subtitle': 'India\'s trusted resale marketplace',
            'btn': 'Start Selling',
            'bg': 'linear-gradient(135deg, #0d0d0d, #1a1a1a, #2d1b69)',
            'accent': '#a855f7',
        },
    ]
    return render(request, 'home.html', {
        'featured_products': featured_products,
        'latest_products': latest_products,
        'categories': categories,
        'banners': banners,
    })


def shop(request):
    products = Product.objects.filter(stock__gt=0)
    categories = Category.objects.all()
    query = request.GET.get('q', '')
    category_slug = request.GET.get('category', '')
    min_price = request.GET.get('min_price', '')
    max_price = request.GET.get('max_price', '')
    sort = request.GET.get('sort', '')

    if query:
        products = products.filter(Q(name__icontains=query) | Q(description__icontains=query))
    if category_slug:
        products = products.filter(category__slug=category_slug)
    if min_price:
        products = products.filter(price__gte=min_price)
    if max_price:
        products = products.filter(price__lte=max_price)
    if sort == 'price_asc':
        products = products.order_by('price')
    elif sort == 'price_desc':
        products = products.order_by('-price')
    elif sort == 'newest':
        products = products.order_by('-created_at')

    return render(request, 'shop.html', {
        'products': products,
        'categories': categories,
        'query': query,
        'selected_category': category_slug,
        'sort': sort,
    })


def product_detail(request, pk):
    product = get_object_or_404(Product, pk=pk)
    related = Product.objects.filter(category=product.category).exclude(pk=pk)[:4]
    return render(request, 'product_detail.html', {
        'product': product,
        'related_products': related,
    })


@login_required
def cart(request):
    cart_items = Cart.objects.filter(user=request.user).select_related('product')
    total = sum(item.subtotal for item in cart_items)
    return render(request, 'cart.html', {'cart_items': cart_items, 'total': total})


@login_required
def add_to_cart(request, pk):
    product = get_object_or_404(Product, pk=pk)
    cart_item, created = Cart.objects.get_or_create(user=request.user, product=product)
    if not created:
        if cart_item.quantity < product.stock:
            cart_item.quantity += 1
            cart_item.save()
    messages.success(request, f'"{product.name}" added to cart!')
    return redirect(request.META.get('HTTP_REFERER', '/'))


@login_required
def remove_from_cart(request, pk):
    Cart.objects.filter(user=request.user, product_id=pk).delete()
    messages.success(request, 'Item removed from cart.')
    return redirect('cart')


@login_required
def update_cart(request, pk):
    action = request.POST.get('action')
    cart_item = get_object_or_404(Cart, user=request.user, product_id=pk)
    if action == 'increase':
        if cart_item.quantity < cart_item.product.stock:
            cart_item.quantity += 1
            cart_item.save()
    elif action == 'decrease':
        if cart_item.quantity > 1:
            cart_item.quantity -= 1
            cart_item.save()
        else:
            cart_item.delete()
    return redirect('cart')


@login_required
def checkout(request):
    cart_items = Cart.objects.filter(user=request.user).select_related('product')
    if not cart_items.exists():
        messages.warning(request, 'Your cart is empty.')
        return redirect('cart')

    total = sum(item.subtotal for item in cart_items)
    total_paise = int(total * 100)

    razorpay_order = {'id': 'demo_order_' + str(int(time_module.time()))}

    return render(request, 'checkout.html', {
        'cart_items': cart_items,
        'total': total,
        'razorpay_order': razorpay_order,
        'razorpay_key': settings.RAZORPAY_KEY_ID,
    })


@login_required
@csrf_exempt
def payment_success(request):
    if request.method == 'POST':
        data = request.POST
        payment_id = data.get('razorpay_payment_id', '') or data.get('payment_id', 'DEMO_' + str(import_time()))
        razorpay_order_id = data.get('razorpay_order_id', '') or data.get('order_id', '')

        cart_items = Cart.objects.filter(user=request.user).select_related('product')
        if not cart_items.exists():
            messages.warning(request, 'Your cart is empty.')
            return redirect('cart')

        total = sum(item.subtotal for item in cart_items)

        order = Order.objects.create(
            user=request.user,
            total_price=total,
            payment_id=payment_id,
            razorpay_order_id=razorpay_order_id,
            order_status='processing',
            shipping_address=data.get('address', ''),
        )

        for item in cart_items:
            OrderItem.objects.create(
                order=order,
                product=item.product,
                quantity=item.quantity,
                price=item.product.price,
            )
            if item.product.stock >= item.quantity:
                item.product.stock -= item.quantity
                item.product.save()

        cart_items.delete()
        messages.success(request, f'🎉 Order #{order.id} placed successfully! Payment ID: {payment_id}')
        return redirect('my_orders')

    return redirect('checkout')


@login_required
def my_orders(request):
    orders = Order.objects.filter(user=request.user).order_by('-created_at').prefetch_related('items__product')
    return render(request, 'my_orders.html', {'orders': orders})


@login_required
def my_listings(request):
    return render(request, 'my_listings.html')


def register_view(request):
    if request.user.is_authenticated:
        return redirect('home')
    form = UserRegistrationForm(request.POST or None)
    if request.method == 'POST' and form.is_valid():
        user = form.save(commit=False)
        user.set_password(form.cleaned_data['password1'])
        user.save()
        login(request, user)
        messages.success(request, f'Welcome, {user.username}! Account created.')
        return redirect('home')
    return render(request, 'register.html', {'form': form})


def login_view(request):
    if request.user.is_authenticated:
        return redirect('home')
    if request.method == 'POST':
        username = request.POST.get('username')
        password = request.POST.get('password')
        user = authenticate(request, username=username, password=password)
        if user:
            login(request, user)
            messages.success(request, f'Welcome back, {user.username}!')
            return redirect(request.GET.get('next', 'home'))
        messages.error(request, 'Invalid username or password.')
    return render(request, 'login.html')


def logout_view(request):
    logout(request)
    messages.success(request, 'Logged out successfully.')
    return redirect('home')


def about(request):
    return render(request, 'about.html')


def contact(request):
    return render(request, 'contact.html')


def faq(request):
    faq_items = [
        ("How do I place an order?", "Browse products, add them to cart, and proceed to checkout. Complete payment via Razorpay to confirm your order."),
        ("What payment methods are accepted?", "We accept all major credit/debit cards, UPI (GPay, PhonePe, Paytm), Net Banking, and popular digital wallets via Razorpay."),
        ("How long does delivery take?", "Standard delivery takes 3-7 business days. Express delivery (1-2 days) is available in select cities."),
        ("Can I return a product?", "Yes! We have a 7-day return policy for most products. Items must be unused and in original packaging."),
        ("How do I track my order?", "Login to your account, go to My Orders, and you'll see the status of all your orders."),
        ("Is it safe to pay on BazaarX?", "Absolutely. All payments are processed by Razorpay with SSL encryption. We never store your card details."),
        ("How do I become a seller?", "Create a free account and contact us. Our seller onboarding team will set up your store within 24 hours."),
        ("What if I receive a damaged product?", "Contact us within 48 hours with photos of the damage. We'll arrange a replacement or full refund."),
    ]
    return render(request, 'faq.html', {'faq_items': faq_items})
