from django.shortcuts import render
from rest_framework.viewsets import ModelViewSet
from rest_framework import generics
from rest_framework.permissions import IsAdminUser,IsAuthenticated,AllowAny
from django_filters.rest_framework import DjangoFilterBackend
from pindodo.serializer import *
from rest_framework.views import APIView
from rest_framework.response import Response
from .permisions import *
from .models import *


class CategoryAPIView(ModelViewSet):
    queryset = Category.objects.all()
    serializer_class = CategorySerializer

    def get_permissions(self):
        if self.request.method == 'GET':
            return [IsAuthenticated()]
        return [IsAdminUser()]






class ProductListCreateAPIView(generics.ListCreateAPIView):
    queryset = Product.objects.all()
    serializer_class = ProductSerializer
    permission_classes = [IsAuthenticated]
    filter_backends =[DjangoFilterBackend]
    filterset_fields = ['category','real_price','group_price']
    def perform_create(self, serializer):
        serializer.save(seller=self.request.user)

    def get_permissions(self):
        if self.request.method == 'GET':
            return [IsAuthenticated()]
        return [IsSeller()]


class ProductUpdateDeleteAPIView(generics.RetrieveUpdateDestroyAPIView):
    queryset = Product.objects.all()
    serializer_class = ProductSerializer


    def get_permissions(self):
        if self.request.method == 'GET':
            return [IsAuthenticated()]
        return [IsAuthenticated(),IsOwnerOrAdmin()]

    
    


class GroupDealListCreateAPIView(generics.ListCreateAPIView):
    queryset = GroupDeal.objects.all()
    serializer_class = GroupDealSerializer
    permission_classes = [IsAuthenticated]
    filter_backends = [DjangoFilterBackend]
    filterset_fields = ['deadline']
    def perform_create(self, serializer):
        serializer.save(creator=self.request.user)

    def get_permissions(self):
            if self.request.method == 'GET':
                return [IsAuthenticated()]
            return [IsBuyer()]
    


class GroupDealDetailAPIView(generics.RetrieveAPIView):
    queryset = GroupDeal.objects.all()
    serializer_class = GroupDealSerializer
    permission_classes = [IsAuthenticated]





class JoinGroupAPIView(APIView):
    permission_classes = [IsBuyer]
    def post(self, request, pk):
        deal = GroupDeal.objects.get(id=pk)
        if deal.status != 'open':
            return Response({'error':'Group closed'})
        if Participation.objects.filter(deal=deal, user=request.user).exists():
            return Response({'error':'Already joined'})
        Participation.objects.create(
            deal=deal,
            user=request.user,
            quantity=request.data.get('quantity',1)
        )
        return Response({'message':'Joined successfully'})



class OrderAPIView(APIView):
    permission_classes = [IsAuthenticated]    
    def get(self, request):
        orders = Order.objects.filter(participation__user=request.user)
        serializer = OrderSerializer(orders, many=True)
        return Response(serializer.data)


    def post(self, request, pk):
        order = Order.objects.get(id=pk)
        if order.participation.user != request.user:
            return Response({'error':'Not your order'}, status=403)
        order.status = 'cancelled'
        order.save()
        return Response({'message':'Order cancelled'}, status=200)
