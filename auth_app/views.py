# auth_app/views.py

from django.http import JsonResponse
from django.views.decorators.csrf import csrf_exempt
from rest_framework.decorators import api_view
import json
import jwt
from datetime import datetime, timedelta
from .models import User
from .serializers import UserSerializer

# Secret key for JWT (should be in settings or env file)
SECRET_KEY = 'your_secret_key'

@csrf_exempt
@api_view(['POST'])
def register(request):
    data = json.loads(request.body)
    serializer = UserSerializer(data=data)
    if serializer.is_valid():
        user = serializer.save()
        return JsonResponse({'message': 'User registered successfully!'}, status=201)
    return JsonResponse(serializer.errors, status=400)

@csrf_exempt
@api_view(['POST'])
def login(request):
    data = json.loads(request.body)
    try:
        user = User.objects.get(username=data['username'])
        if user.password == data['password']:  # Here, implement proper password hashing
            token = jwt.encode({
                'username': user.username,
                'exp': datetime.utcnow() + timedelta(hours=1)
            }, SECRET_KEY, algorithm='HS256')
            return JsonResponse({'token': token}, status=200)
        return JsonResponse({'message': 'Invalid credentials'}, status=401)
    except User.DoesNotExist:
        return JsonResponse({'message': 'User does not exist'}, status=404)
