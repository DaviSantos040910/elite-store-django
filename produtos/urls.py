from django.urls import path
from . import views
from . import views_stripe
from . import views_chat

app_name = 'produtos'

urlpatterns = [
    # Homepage
    path('', views.home, name='home'),
    
    # Products
    path('produtos/', views.product_list, name='product_list'),
    path('produto/<slug:slug>/', views.product_detail, name='detail'),
    
    # Categories & Brands
    path('categoria/<slug:slug>/', views.product_list, name='category'),
    path('marca/<slug:slug>/', views.product_list, name='brand'),

    # Cart
    path('carrinho/', views.cart, name='cart'),
    path('adicionar-carrinho/<int:product_id>/', views.add_to_cart, name='add_to_cart'),
    path('atualizar-carrinho/<int:product_id>/', views.update_cart, name='update_cart'),
    path('remover-carrinho/<int:product_id>/', views.remove_from_cart, name='remove_from_cart'),
    
    # Checkout
    path('checkout/', views.checkout, name='checkout'),
    path('pedido-sucesso/<int:order_id>/', views.order_success, name='order_success'),
    
    # Stripe
    path('create-checkout-session/', views_stripe.create_checkout_session, name='create_checkout_session'),
    path('checkout/success/', views_stripe.checkout_success, name='checkout_success'),
    path('checkout/cancel/', views_stripe.checkout_cancel, name='checkout_cancel'),
    path('webhook/stripe/', views_stripe.stripe_webhook, name='stripe_webhook'),

    # Chat
    path('api/chat/', views_chat.chat_api, name='chat_api'),

    # User
    path('perfil/', views.profile, name='profile'),
    path('favoritos/', views.favorites, name='favorites'),
    path('toggle-favorito/<int:product_id>/', views.toggle_favorite, name='toggle_favorite'),
    path('remover-favorito/<int:favorite_id>/', views.remove_favorite, name='remove_favorite'),
    
    # Auth
    path('cadastro/', views.signup, name='signup'),
    path('pedido/<int:pk>/', views.order_detail, name='order_detail'),
]
