from django.contrib import admin
from .models import Book, Order

# Book Admin
admin.site.register(Book)

# Order Admin
class OrderAdmin(admin.ModelAdmin):
    list_display = ['book_title', 'user', 'book_price', 'status', 'created_at']

    # Book title দেখানোর জন্য method
    def book_title(self, obj):
        return obj.book_title
    book_title.admin_order_field = 'book_title'
    book_title.short_description = 'Book Title'

    # Book price দেখানোর জন্য method
    def book_price(self, obj):
        return obj.price
    book_price.admin_order_field = 'price'
    book_price.short_description = 'Price'

admin.site.register(Order, OrderAdmin)
