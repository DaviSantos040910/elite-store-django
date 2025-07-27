from django.urls import path
from . import views

app_name = 'produtos'

urlpatterns = [
    # Homepage
    path('', views.home, name='home'),
    
    # Products
    path('produtos/', views.product_list, name='product_list'),
    path('produto/<slug:slug>/', views.product_detail, name='detail'),
    
    # Cart
    path('carrinho/', views.cart, name='cart'),
    path('adicionar-carrinho/<int:product_id>/', views.add_to_cart, name='add_to_cart'),
    path('atualizar-carrinho/<int:product_id>/', views.update_cart, name='update_cart'),
    path('remover-carrinho/<int:product_id>/', views.remove_from_cart, name='remove_from_cart'),
    
    # Checkout
    path('checkout/', views.checkout, name='checkout'),
    path('pedido-sucesso/<int:order_id>/', views.order_success, name='order_success'),
    
    # User
    path('perfil/', views.profile, name='profile'),
    path('favoritos/', views.favorites, name='favorites'),
    path('toggle-favorito/<int:product_id>/', views.toggle_favorite, name='toggle_favorite'),
    path('remover-favorito/<int:favorite_id>/', views.remove_favorite, name='remove_favorite'),
    
    # Auth
    path('cadastro/', views.signup, name='signup'),
]
