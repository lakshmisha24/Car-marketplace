# cars/views.py
from rest_framework import viewsets, status
from rest_framework.permissions import AllowAny, IsAuthenticated
from rest_framework.response import Response
from rest_framework.decorators import action
from django_filters.rest_framework import DjangoFilterBackend
from rest_framework.filters import SearchFilter, OrderingFilter

from .models import Car, Wishlist
from .serializers import CarSerializer, WishlistSerializer
from .permissions import IsSeller, IsBuyer, IsSellerOrReadOnly

class CarViewSet(viewsets.ModelViewSet):
    """
    ViewSet for Car CRUD operations
    Anyone can view, only sellers can create/update/delete
    """
    queryset = Car.objects.all().order_by('-created_at')
    serializer_class = CarSerializer
    
    # Filtering & Searching
    filter_backends = [DjangoFilterBackend, SearchFilter, OrderingFilter]
    search_fields = ['title', 'brand', 'model', 'city', 'description']
    ordering_fields = ['price', 'year', 'km_driven', 'created_at']
    
    # Dynamic permissions
    def get_permissions(self):
        if self.action in ['create', 'update', 'partial_update', 'destroy']:
            return [IsSeller()]  # Only sellers can modify
        return [AllowAny()]  # Anyone can view
    
    # Auto-set seller when creating
    def perform_create(self, serializer):
        serializer.save(seller=self.request.user)


class WishlistViewSet(viewsets.ModelViewSet):
    """
    ViewSet for Wishlist operations
    Only buyers can add/remove from wishlist
    """
    serializer_class = WishlistSerializer
    permission_classes = [IsBuyer]  # Only buyers
    
    def get_queryset(self):
        # Users can only see their own wishlist
        return Wishlist.objects.filter(user=self.request.user)
    
    def perform_create(self, serializer):
        # Auto-set user from request
        serializer.save(user=self.request.user)
    
    @action(detail=False, methods=['get'])
    def my_wishlist(self, request):
        """Get current user's wishlist"""
        wishlist = Wishlist.objects.filter(user=request.user)
        serializer = self.get_serializer(wishlist, many=True)
        return Response(serializer.data)