from django.shortcuts import render, redirect
from django.contrib import messages
from django.contrib.auth import authenticate, login, logout
from django.contrib.auth.decorators import login_required
from django.contrib.auth.models import User
from .models import Order


# ===========================
# 📚 20 Books Data
# ===========================
BOOKS_DATA = [
    {'id': 1, 'title': 'অবল তাবল', 'author': 'সুকুমার রায়', 'category': 'ছড়া', 'price': 250, 'image': 'images/book1.jpg'},
    {'id': 2, 'title': 'আজ হিমুর বিয়ে', 'author': 'হুমায়ূন আহমেদ', 'category': 'উপন্যাস', 'price': 300, 'image': 'images/book2.jpg'},
    {'id': 3, 'title': 'চিলেকোঠার সেপাই', 'author': 'আখতারুজ্জামান ইলিয়াস', 'category': 'আত্মজীবনী', 'price': 280, 'image': 'images/book3.jpg'},
    {'id': 4, 'title': 'দেশে বিদেশে', 'author': 'সৈয়দ মুজতবা আলী', 'category': 'ভ্রমণ কাহিনি', 'price': 320, 'image': 'images/book4.jpg'},
    {'id': 5, 'title': 'ধ্বংস পাহাড়', 'author': 'কাজী আনোয়ার হোসেন', 'category': 'রোমাঞ্চ', 'price': 350, 'image': 'images/book5.jpg'},
    {'id': 6, 'title': 'একাত্তরের দিনগুলি', 'author': 'জাহানারা ইমাম', 'category': 'স্মৃতিকথা', 'price': 300, 'image': 'images/book6.jpg'},
    {'id': 7, 'title': 'হাঙর নদী গ্রেনেড', 'author': 'সেলিনা হোসেন', 'category': 'উপন্যাস', 'price': 280, 'image': 'images/book7.jpg'},
    {'id': 8, 'title': 'ঝামেলা', 'author': 'হুমায়ূন আহমেদ', 'category': 'উপন্যাস', 'price': 260, 'image': 'images/book8.jpg'},
    {'id': 9, 'title': 'কোথাও কেউ নেই', 'author': 'হুমায়ূন আহমেদ', 'category': 'উপন্যাস', 'price': 300, 'image': 'images/book9.jpg'},
    {'id': 10, 'title': 'কৃতদাসের হাসি', 'author': 'শওকত ওসমান', 'category': 'উপন্যাস', 'price': 270, 'image': 'images/book10.jpg'},
    {'id': 11, 'title': 'লজ্জা', 'author': 'তসলিমা নাসরিন', 'category': 'উপন্যাস', 'price': 320, 'image': 'images/book11.jpg'},
    {'id': 12, 'title': 'মা', 'author': 'আনিসুল হক', 'category': 'উপন্যাস', 'price': 300, 'image': 'images/book12.jpg'},
    {'id': 13, 'title': 'মহাকাশে মোহতাশ', 'author': 'মুহাম্মদ জাফর ইকবাল', 'category': 'বিজ্ঞান কল্পকাহিনি', 'price': 350, 'image': 'images/book13.jpg'},
    {'id': 14, 'title': 'নন্দিত নরকে', 'author': 'হুমায়ূন আহমেদ', 'category': 'উপন্যাস', 'price': 280, 'image': 'images/book14.jpg'},
    {'id': 15, 'title': 'অন্ধকারের একশো বছর', 'author': 'সেলিনা হোসেন', 'category': 'ঐতিহাসিক উপন্যাস', 'price': 400, 'image': 'images/book15.jpg'},
    {'id': 16, 'title': 'প্রজেক্ট নেবুলা', 'author': 'মুহাম্মদ জাফর ইকবাল', 'category': 'বিজ্ঞান কল্পকাহিনি', 'price': 380, 'image': 'images/book16.jpg'},
    {'id': 17, 'title': 'রূপসী বাংলা', 'author': 'জীবনানন্দ দাশ', 'category': 'কবিতা', 'price': 260, 'image': 'images/book17.jpg'},
    {'id': 18, 'title': 'শনখনীল কারাগার', 'author': 'হুমায়ূন আহমেদ', 'category': 'উপন্যাস', 'price': 300, 'image': 'images/book18.jpg'},
    {'id': 19, 'title': 'শ্রাবণ মেঘের দিন', 'author': 'হুমায়ূন আহমেদ', 'category': 'উপন্যাস', 'price': 290, 'image': 'images/book19.jpg'},
    {'id': 20, 'title': 'টেনিদা সমগ্র', 'author': 'নারায়ণ গঙ্গোপাধ্যায়', 'category': 'রোমাঞ্চ', 'price': 450, 'image': 'images/book20.jpg'},
]


# ===========================
# Public Views
# ===========================
def about(request):
    return render(request, 'about.html')


def contact(request):
    return render(request, 'contact.html')


def signin(request):
    if request.method == "POST":
        username = request.POST.get('username', '').strip()
        password = request.POST.get('password', '').strip()

        if not username or not password:
            messages.error(request, "Username and password required")
            return render(request, 'signin.html')

        user = authenticate(request, username=username, password=password)
        if user:
            login(request, user)
            return redirect('index')

        messages.error(request, "Invalid credentials")

    return render(request, 'signin.html')


def signup(request):
    if request.method == "POST":
        username = request.POST.get('username', '').strip()
        email = request.POST.get('email', '').strip()
        password = request.POST.get('password', '').strip()

        if not username or not email or not password:
            messages.error(request, "All fields required")
            return render(request, 'signup.html')

        if User.objects.filter(username=username).exists():
            messages.error(request, "Username already exists")
            return render(request, 'signup.html')

        if User.objects.filter(email=email).exists():
            messages.error(request, "Email already exists")
            return render(request, 'signup.html')

        User.objects.create_user(username=username, email=email, password=password)
        messages.success(request, "Account created successfully. Please sign in.")
        return redirect('signin')

    return render(request, 'signup.html')


def logout_view(request):
    logout(request)
    return redirect('signin')


# ===========================
# Protected Views
# ===========================
@login_required(login_url='signin')
def index(request):
    cart = request.session.get('cart', [])
    return render(request, 'index.html', {'books_count': len(cart)})


@login_required(login_url='signin')
def books(request):
    cart = [int(x) for x in request.session.get('cart', [])]
    return render(request, 'books.html', {'books': BOOKS_DATA, 'cart': cart})


@login_required(login_url='signin')
def add_to_cart(request, book_id):
    cart = [int(x) for x in request.session.get('cart', [])]

    if book_id not in cart:
        cart.append(book_id)
        request.session['cart'] = cart
        messages.success(request, "Book added to cart")

    return redirect('books')


@login_required(login_url='signin')
def remove_from_cart(request, book_id):
    cart = [int(x) for x in request.session.get('cart', [])]

    if book_id in cart:
        cart.remove(book_id)
        request.session['cart'] = cart
        messages.success(request, "Book removed from cart")

    return redirect('cart')


@login_required(login_url='signin')
def sale(request):
    cart_ids = [int(x) for x in request.session.get('cart', [])]
    cart_books = [b for b in BOOKS_DATA if b['id'] in cart_ids]
    total_price = sum(b['price'] for b in cart_books)

    return render(request, 'cart.html', {
        'cart_books': cart_books,
        'total_price': total_price
    })


@login_required(login_url='signin')
def buy_now(request, book_id):
    cart = [int(x) for x in request.session.get('cart', [])]

    # Remove book from cart
    if book_id in cart:
        cart.remove(book_id)
        request.session['cart'] = cart

    # Save order
    book = next((b for b in BOOKS_DATA if b['id'] == book_id), None)
    if book:
        Order.objects.create(
            user=request.user,
            book_id=book['id'],
            book_title=book['title'],
            book_author=book['author'],
            book_category=book['category'],
            price=book['price'],
            status='PENDING'
        )
        messages.success(request, f"{book['title']} purchased successfully!")

    return redirect('orders')


@login_required(login_url='signin')
def orders(request):
    orders = Order.objects.filter(user=request.user).order_by('-created_at')
    return render(request, 'orders.html', {'orders': orders})
