from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth import login, logout, authenticate
from django.contrib.auth.decorators import login_required
from .models import Category, Order, Product, Favorite
from .forms import RegistrationForm
from django.contrib.auth.forms import AuthenticationForm
from .cart import Cart
from django.db.models import Q

def index(request):
    categories = Category.objects.all()
    popular_products = Product.objects.all()[:10]
    return render(request, 'main/index.html', { # Исправлено на main/
        'categories': categories,
        'popular_products': popular_products,
        'cart': Cart(request)
    })

def register_view(request):
    if request.method == 'POST':
        form = RegistrationForm(request.POST, request.FILES)
        if form.is_valid():
            user = form.save(commit=False)
            user.set_password(form.cleaned_data['password'])
            user.save()
            if request.FILES.get('avatar'):
                user.profile.avatar = request.FILES['avatar']
                user.profile.save()
            login(request, user)
            return redirect('main:index')
    else:
        form = RegistrationForm()
    return render(request, 'main/register.html', {'form': form})

def login_view(request):
    if request.method == 'POST':
        form = AuthenticationForm(data=request.POST)
        if form.is_valid():
            user = form.get_user()
            login(request, user)
            return redirect('main:index')
    else:
        form = AuthenticationForm()
    return render(request, 'main/login.html', {'form': form})

def logout_view(request):
    logout(request)
    return redirect('main:index')

def cart_detail(request):
    cart = Cart(request)
    return render(request, 'main/cart.html', {'cart': cart})

#def cart_add(request, product_id):
 #   cart = Cart(request)
  #  product = get_object_or_404(Product, id=product_id)
   # cart.add(product=product)
    #return redirect('main:cart_detail')


def cart_add(request, product_id):
    cart = Cart(request)
    product = get_object_or_404(Product, id=product_id)
    cart.add(product=product, quantity=1, override_quantity=False) # override=False прибавляет +1
    return redirect('main:cart_detail')

def cart_decrement(request, product_id):
    cart = Cart(request)
    product = get_object_or_404(Product, id=product_id)
    cart.decrement(product=product) # Нужно добавить метод decrement в cart.py
    return redirect('main:cart_detail')



def cart_remove(request, product_id):
    cart = Cart(request)
    product = get_object_or_404(Product, id=product_id)
    cart.remove(product)
    return redirect('main:cart_detail')

@login_required
def favorite_list(request):
    favorites = Favorite.objects.filter(user=request.user)
    return render(request, 'main/favorites.html', {'favorites': favorites})

@login_required
def favorite_toggle(request, product_id):
    product = get_object_or_404(Product, id=product_id)
    favorite, created = Favorite.objects.get_or_create(user=request.user, product=product)
    if not created:
        favorite.delete()
    return redirect(request.META.get('HTTP_REFERER', 'main:index'))


@login_required
def checkout(request):
    cart = Cart(request)
    if request.method == 'POST':
        # Простое сохранение данных из POST
        Order.objects.create(
            user=request.user,
            address=request.POST.get('address'),
            house=request.POST.get('house'),
            building=request.POST.get('building'),
            floor=request.POST.get('floor'),
            apartment=request.POST.get('apartment'),
            total_price=cart.get_total_price()
        )
        cart.clear()
        return render(request, 'main/success.html') # Создайте этот шаблон
    return render(request, 'main/checkout.html', {'cart': cart})