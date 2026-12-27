from django.shortcuts import render
from rest_framework.response import Response
from rest_framework import status
from django.contrib.auth import authenticate
from django.contrib.auth.models import User
from rest_framework import generics
from rest_framework.views import APIView
from accaunt.serializer import *
from django.contrib.auth.password_validation import validate_password
from rest_framework.permissions import IsAuthenticated,AllowAny
from rest_framework_simplejwt.serializers import TokenRefreshSerializer
from django.contrib.auth.decorators import login_required
from rest_framework_simplejwt.tokens import RefreshToken

class RegisterApi(generics.CreateAPIView):
    serializer_class = RegisterSerilaizer
    permission_classes = [AllowAny]
    
class LoginApi(APIView):
    def post(self,request):
        username = request.data.get('username')
        password = request.data.get('password')
        if  not password or not username:
            return Response({'erorr':'Passwords must be match'},status=status.HTTP_400_BAD_REQUEST)
        user = authenticate(request, username=username, password=password)
        if user is not None:
            refresh = RefreshToken.for_user(user=user)
            return Response({
                "access": str(refresh.access_token),
                "refresh": str(refresh)
            },status=status.HTTP_200_OK)
        return Response({"error": "Invalid credentials"},status=status.HTTP_400_BAD_REQUEST)
    
    
class RefreshTokenAPIView(APIView):
    permission_classes = [AllowAny]
    def post(self, request):
        serializer = TokenRefreshSerializer(data=request.data)
        try:
            serializer.is_valid(raise_exception=True)
            return Response(serializer.validated_data,status=status.HTTP_200_OK)
        except Exception as error:
            return Response({"error":str(error)},status=status.HTTP_400_BAD_REQUEST)
        
        

class LogoutApi(APIView):
    def post(self,request):
        tokens = request.data.get('refresh')
        if not tokens:
            return Response({'error':"Invalid refresh token"},status=status.HTTP_400_BAD_REQUEST)
        try:
            refresh = RefreshToken(tokens)
            if str(refresh.payload['user_id']) != str(request.user.id):
                return Response({'error':'Invalid tokens'},status=status.HTTP_400_BAD_REQUEST)
            refresh.blacklist()
            return Response({"message":"logout"},status=status.HTTP_200_OK)
        except Exception as error:
            return Response({'error':str(error)},status=status.HTTP_400_BAD_REQUEST)
