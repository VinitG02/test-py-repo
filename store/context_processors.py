from .models import Cart, Category


def cart_count(request):
    count = 0
    if request.user.is_authenticated:
        count = Cart.objects.filter(user=request.user).count()
    categories = Category.objects.all()
    return {'cart_count': count, 'all_categories': categories}
