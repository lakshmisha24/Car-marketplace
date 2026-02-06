"""
URL configuration for config project.

The `urlpatterns` list routes URLs to views. For more information please see:
    https://docs.djangoproject.com/en/5.2/topics/http/urls/
Examples:
Function views
    1. Add an import:  from my_app import views
    2. Add a URL to urlpatterns:  path('', views.home, name='home')
Class-based views
    1. Add an import:  from other_app.views import Home
    2. Add a URL to urlpatterns:  path('', Home.as_view(), name='home')
Including another URLconf
    1. Import the include() function: from django.urls import include, path
    2. Add a URL to urlpatterns:  path('blog/', include('blog.urls'))
"""
from django.contrib import admin
from django.urls import path, include
from django.http import JsonResponse
from django.shortcuts import redirect


# Redirect root to API or show welcome message
def root_redirect(request):
    return JsonResponse({
        'message': 'Car Marketplace API',
        'endpoints': {
            'admin_panel': '/admin/',
            'api_root': '/api/',
            'cars': '/api/cars/',
            'auth': '/api/auth/'
        },
        'docs': 'Visit /api/cars/ to see car listings'
    })



urlpatterns = [
    path('', root_redirect),
    path('admin/', admin.site.urls),
    path('api/auth/', include('accounts.urls')),
    path('api/', include('cars.urls')), 
]
