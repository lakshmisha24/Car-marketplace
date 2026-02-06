from django.urls import path
from django.http import JsonResponse

def debug_view(request):
    return JsonResponse({
        'status': 'debug',
        'message': 'Direct view works',
        'path': request.path
    })

urlpatterns = [
    path('debug/', debug_view),
]
