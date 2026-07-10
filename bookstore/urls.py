from django.urls import path
from . import views

urlpatterns = [

    # --------------------
    # Home
    # --------------------
    path('', views.index, name='index'),

    # --------------------
    # Books
    # --------------------
    path('books/', views.books, name='books'),
    path('add-to-cart/<int:book_id>/', views.add_to_cart, name='add_to_cart'),

    # --------------------
    # Cart / Sale
    # --------------------
    path('cart/', views.sale, name='cart'),  # cart == sale page
    path('remove-from-cart/<int:book_id>/', views.remove_from_cart, name='remove_from_cart'),

    # --------------------
    # Buy & Orders
    # --------------------
    path('buy/<int:book_id>/', views.buy_now, name='buy_now'),
    path('orders/', views.orders, name='orders'),

    # --------------------
    # Authentication
    # --------------------
    path('signin/', views.signin, name='signin'),
    path('signup/', views.signup, name='signup'),
    path('logout/', views.logout_view, name='logout'),

    # --------------------
    # Static Pages
    # --------------------
    path('about/', views.about, name='about'),
    path('contact/', views.contact, name='contact'),
]
