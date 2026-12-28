from django.urls import path, include
from rest_framework.routers import DefaultRouter
from .views import *
from django.views.generic import TemplateView
from django.conf import settings
from django.conf.urls.static import static



router = DefaultRouter()
router.register('',CategoryAPIView,basename='category')
urlpatterns = [
    path('category/',include(router.urls)),
    path('products/',ProductListCreateAPIView.as_view(),name='product_list'),
    path('products/<int:pk>/',ProductUpdateDeleteAPIView.as_view(),name='product_detail'),
    path('deals/',GroupDealListCreateAPIView.as_view(),name='group_deals'),
    path('deals/<int:pk>/',GroupDealDetailAPIView.as_view(),name='group_details'),
    path('orders/', OrderAPIView.as_view(),name='order'),
    path('orders/<int:pk>/cancel/', OrderAPIView.as_view(),name='order_cansel'),
    path('deals/<int:pk>/join/',JoinGroupAPIView.as_view(),name='Join'),
    path('app/',TemplateView.as_view(template_name='index.html'), name='app')
] + static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)
    
