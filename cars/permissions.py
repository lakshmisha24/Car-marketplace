from rest_framework.permissions import BasePermission, SAFE_METHODS

class IsSeller(BasePermission):
    """Only sellers can access"""
    def has_permission(self, request, view):
        return request.user.is_authenticated and request.user.role == 'seller'

class IsBuyer(BasePermission):
    """Only buyers can access"""
    def has_permission(self, request, view):
        return request.user.is_authenticated and request.user.role == 'buyer'

class IsSellerOrReadOnly(BasePermission):
    """
    Sellers can edit, anyone can view
    SAFE_METHODS = GET, HEAD, OPTIONS
    """
    def has_permission(self, request, view):
        # Allow read-only for everyone
        if request.method in SAFE_METHODS:
            return True
        # Allow write only for sellers
        return request.user.is_authenticated and request.user.role == 'seller'
