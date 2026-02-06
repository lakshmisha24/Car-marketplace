from django.urls import path, include
from rest_framework.routers import DefaultRouter
from .views import CarViewSet, WishlistViewSet
from django.http import JsonResponse

# Simple test view
def test_view(request):
    return JsonResponse({
        'status': 'success',
        'message': 'Cars app is working!',
        'cars_endpoint': '/api/cars/'
    })

router = DefaultRouter()
router.register('cars', CarViewSet, basename='car')
router.register('wishlist', WishlistViewSet, basename='wishlist')

urlpatterns = [
    path('test/', test_view),  # Test endpoint
    path('', include(router.urls)),
]