# cars/serializers.py
from rest_framework import serializers
from .models import Car, Wishlist

class CarSerializer(serializers.ModelSerializer):
    class Meta:
        model = Car
        fields = '__all__'
        read_only_fields = ['seller', 'created_at']

class WishlistSerializer(serializers.ModelSerializer):
    car = CarSerializer(read_only=True)  # Include full car details
    
    class Meta:
        model = Wishlist
        fields = ['id', 'car', 'created_at']