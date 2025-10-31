from django.shortcuts import render
from rest_framework import viewsets
from .models import Login
from .serializer import LoginSerializer

# Create your views here.

class LoginViewSet(viewsets.ModelViewSet):
    queryset = Login.objects.all()
    serializer_class = LoginSerializer