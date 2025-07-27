from django.shortcuts import render, get_object_or_404, redirect
from django.contrib.auth.decorators import login_required
from django.contrib.auth import login, authenticate
from django.contrib.auth.forms import UserCreationForm
from django.contrib import messages
from django.http import JsonResponse
from django.db.models import Q
from django.core.paginator import Paginator
from .models import Product, Category, Brand, Order, OrderItem, Favorite
from decimal import Decimal
import json


def home(request):
    """Homepage with banner, categories and featured products"""
    categories = Category.objects.all()[:6]
    featured_products = Product.objects.filter(featured=True, active=True)[:8]
    
    context = {
        'categories': categories,
        'featured_products': featured_products,
    }
    return render(request, 'produtos/home.html', context)


def product_list(request):
    """Product listing with filters"""
    products = Product.objects.filter(active=True)
    categories = Category.objects.all()
    brands = Brand.objects.all()
    
    # Filters
    category_slug = request.GET.get('category')
    brand_slug = request.GET.get('brand')
    search = request.GET.get('search')
    min_price = request.GET.get('min_price')
    max_price = request.GET.get('max_price')
    
    if category_slug:
        products = products.filter(category__slug=category_slug)
    
    if brand_slug:
        products = products.filter(brand__slug=brand_slug)
    
    if search:
        products = products.filter(
            Q(name__icontains=search) | Q(description__icontains=search)
        )
    
    if min_price:
        try:
            products = products.filter(price__gte=Decimal(min_price))
        except:
            pass
    
    if max_price:
        try:
            products = products.filter(price__lte=Decimal(max_price))
        except:
            pass
    
    # Pagination
    paginator = Paginator(products, 12)
    page_number = request.GET.get('page')
    page_obj = paginator.get_page(page_number)
    
    context = {
        'page_obj': page_obj,
        'categories': categories,
        'brands': brands,
        'current_category': category_slug,
        'current_brand': brand_slug,
        'current_search': search,
        'current_min_price': min_price,
        'current_max_price': max_price,
    }
    return render(request, 'produtos/product_list.html', context)


def product_detail(request, slug):
    """Product detail page"""
    product = get_object_or_404(Product, slug=slug, active=True)
    is_favorite = False
    
    if request.user.is_authenticated:
        is_favorite = Favorite.objects.filter(user=request.user, product=product).exists()
    
    parcela = (product.price / Decimal('12')).quantize(Decimal('0.01'))

    context = {
        'product': product,
        'is_favorite': is_favorite,
        'parcela': parcela,
    }
    return render(request, 'produtos/product_detail.html', context)


def add_to_cart(request, product_id):
    """Add product to cart (session-based)"""
    if request.method == 'POST':
        product = get_object_or_404(Product, id=product_id, active=True)
        quantity = int(request.POST.get('quantity', 1))
        
        cart = request.session.get('cart', {})
        
        if str(product_id) in cart:
            cart[str(product_id)]['quantity'] += quantity
        else:
            cart[str(product_id)] = {
                'name': product.name,
                'price': str(product.price),
                'quantity': quantity,
                'image': product.image.url if product.image else '',
            }
        
        request.session['cart'] = cart
        messages.success(request, f'{product.name} adicionado ao carrinho!')
        
        if request.headers.get('X-Requested-With') == 'XMLHttpRequest':
            return JsonResponse({'success': True, 'message': 'Produto adicionado ao carrinho!'})
        
        return redirect('produtos:cart')
    
    return redirect('produtos:home')


def cart(request):
    """Cart page"""
    cart = request.session.get('cart', {})
    cart_items = []
    total = Decimal('0')
    
    for product_id, item in cart.items():
        try:
            product = Product.objects.get(id=product_id, active=True)
            subtotal = Decimal(item['price']) * item['quantity']
            cart_items.append({
                'product': product,
                'quantity': item['quantity'],
                'price': Decimal(item['price']),
                'subtotal': subtotal,
            })
            total += subtotal
        except Product.DoesNotExist:
            # Remove invalid products from cart
            del cart[product_id]
            request.session['cart'] = cart
    
    context = {
        'cart_items': cart_items,
        'total': total,
    }
    return render(request, 'produtos/cart.html', context)


def update_cart(request, product_id):
    """Update cart item quantity"""
    if request.method == 'POST':
        quantity = int(request.POST.get('quantity', 1))
        cart = request.session.get('cart', {})
        
        if str(product_id) in cart:
            if quantity > 0:
                cart[str(product_id)]['quantity'] = quantity
            else:
                del cart[str(product_id)]
            
            request.session['cart'] = cart
            messages.success(request, 'Carrinho atualizado!')
    
    return redirect('produtos:cart')


def remove_from_cart(request, product_id):
    """Remove item from cart"""
    cart = request.session.get('cart', {})
    
    if str(product_id) in cart:
        del cart[str(product_id)]
        request.session['cart'] = cart
        messages.success(request, 'Item removido do carrinho!')
    
    return redirect('produtos:cart')


def checkout(request):
    """Checkout page"""
    cart = request.session.get('cart', {})
    
    if not cart:
        messages.error(request, 'Seu carrinho está vazio!')
        return redirect('produtos:cart')
    
    if request.method == 'POST':
        # Process order
        name = request.POST.get('name')
        email = request.POST.get('email')
        phone = request.POST.get('phone')
        address = request.POST.get('address')
        payment_method = request.POST.get('payment_method')
        
        # Calculate total
        total = Decimal('0')
        for product_id, item in cart.items():
            total += Decimal(item['price']) * item['quantity']
        
        # Create order
        order = Order.objects.create(
            name=name,
            email=email,
            phone=phone,
            address=address,
            payment_method=payment_method,
            total=total,
            user=request.user if request.user.is_authenticated else None,
        )
        
        # Create order items
        for product_id, item in cart.items():
            try:
                product = Product.objects.get(id=product_id)
                OrderItem.objects.create(
                    order=order,
                    product=product,
                    quantity=item['quantity'],
                    price=Decimal(item['price']),
                )
            except Product.DoesNotExist:
                pass
        
        # Clear cart
        request.session['cart'] = {}
        
        return redirect('produtos:order_success', order_id=order.id)
    
    # Calculate cart total for display
    cart_items = []
    total = Decimal('0')
    
    for product_id, item in cart.items():
        try:
            product = Product.objects.get(id=product_id, active=True)
            subtotal = Decimal(item['price']) * item['quantity']
            cart_items.append({
                'product': product,
                'quantity': item['quantity'],
                'price': Decimal(item['price']),
                'subtotal': subtotal,
            })
            total += subtotal
        except Product.DoesNotExist:
            pass
    
    context = {
        'cart_items': cart_items,
        'total': total,
    }
    return render(request, 'produtos/checkout.html', context)


def order_success(request, order_id):
    """Order success page"""
    order = get_object_or_404(Order, id=order_id)
    
    context = {
        'order': order,
    }
    return render(request, 'produtos/order_success.html', context)


@login_required
def profile(request):
    """User profile page"""
    orders = Order.objects.filter(user=request.user).order_by('-date')
    
    context = {
        'orders': orders,
    }
    return render(request, 'produtos/profile.html', context)


@login_required
def favorites(request):
    """User favorites page"""
    favorites = Favorite.objects.filter(user=request.user).select_related('product')
    
    context = {
        'favorites': favorites,
    }
    return render(request, 'produtos/favorites.html', context)


@login_required
def toggle_favorite(request, product_id):
    """Toggle product favorite status"""
    if request.method == 'POST':
        product = get_object_or_404(Product, id=product_id, active=True)
        favorite, created = Favorite.objects.get_or_create(
            user=request.user,
            product=product
        )
        
        if not created:
            favorite.delete()
            is_favorite = False
            message = 'Produto removido dos favoritos!'
        else:
            is_favorite = True
            message = 'Produto adicionado aos favoritos!'
        
        if request.headers.get('X-Requested-With') == 'XMLHttpRequest':
            return JsonResponse({
                'success': True,
                'is_favorite': is_favorite,
                'message': message
            })
        
        messages.success(request, message)
        return redirect('produtos:detail', slug=product.slug)
    
    return redirect('produtos:home')


@login_required
def remove_favorite(request, favorite_id):
    """Remove favorite"""
    favorite = get_object_or_404(Favorite, id=favorite_id, user=request.user)
    favorite.delete()
    messages.success(request, 'Produto removido dos favoritos!')
    return redirect('produtos:favorites')


def signup(request):
    """User signup"""
    if request.method == 'POST':
        form = UserCreationForm(request.POST)
        if form.is_valid():
            user = form.save()
            username = form.cleaned_data.get('username')
            messages.success(request, f'Conta criada para {username}!')
            user = authenticate(username=username, password=form.cleaned_data.get('password1'))
            if user:
                login(request, user)
            return redirect('produtos:home')
    else:
        form = UserCreationForm()
    
    return render(request, 'registration/signup.html', {'form': form})
