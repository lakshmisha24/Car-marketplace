# cars/admin.py
from django.contrib import admin
from .models import Car, Wishlist

@admin.register(Car)
class CarAdmin(admin.ModelAdmin):
    list_display = ['title', 'brand', 'model', 'price', 'city', 'seller', 'created_at']
    list_filter = ['brand', 'fuel_type', 'city', 'created_at']
    search_fields = ['title', 'brand', 'model', 'city']

@admin.register(Wishlist)
class WishlistAdmin(admin.ModelAdmin):
    list_display = ['user', 'car', 'created_at']
    list_filter = ['created_at']