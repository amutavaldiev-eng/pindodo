from django.shortcuts import render
from rest_framework.viewsets import ModelViewSet
from rest_framework import generics
from rest_framework.permissions import IsAdminUser,IsAuthenticated,AllowAny
from django_filters.rest_framework import DjangoFilterBackend
from pindodo.serializer import *
from .permisions import *
from .models import *


class CategoryAPIView(ModelViewSet):
    queryset = Category.objects.all()
    serializer_class = CategorySerializer






class ProductListCreateAPIView(generics.ListCreateAPIView):
    queryset = Product.objects.all()
    serializer_class = ProductSerializer
    permission_classes = [IsAuthenticated]
    filter_backends =[DjangoFilterBackend]
    filterset_fields = ['category','real_price','group_price']
    def perform_create(self, serializer):
        serializer.save(seller=self.request.user)


class ProductUpdateDeleteAPIView(generics.RetrieveUpdateDestroyAPIView):
    queryset = Product.objects.all()
    serializer_class = ProductSerializer
    permission_classes = [IsAuthenticated]
    
    


class GroupDealListCreateAPIView(generics.ListCreateAPIView):
    queryset = GroupDeal.objects.all()
    serializer_class = GroupDealSerializer
    permission_classes = [IsAuthenticated]
    filter_backends = [DjangoFilterBackend]
    filterset_fields = ['deadline']
    def perform_create(self, serializer):
        serializer.save(creator=self.request.user)


class GroupDealDetailAPIView(generics.RetrieveAPIView):
    queryset = GroupDeal.objects.all()
    serializer_class = GroupDealSerializer
    permission_classes = [IsAuthenticated]


