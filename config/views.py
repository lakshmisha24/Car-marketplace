from rest_framework.decorators import api_view, permission_classes
from rest_framework.permissions import AllowAny
from rest_framework.response import Response

@api_view(['GET'])
@permission_classes([AllowAny])
def test_endpoint(request):
    return Response({
        'message': 'Backend is connected!',
        'status': 'success',
        'data': [
            {'id': 1, 'title': 'Test Car 1', 'price': 500000},
            {'id': 2, 'title': 'Test Car 2', 'price': 750000}
        ]
    })