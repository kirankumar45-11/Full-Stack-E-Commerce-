from django.urls import path
from . import views

app_name = 'orders'

urlpatterns = [
    path('checkout/', views.CheckoutView.as_view(), name='checkout'),
    path('order-history/', views.OrderHistoryView.as_view(), name='order_history'),
    path('order-detail/<int:pk>/', views.OrderDetailView.as_view(), name='order_detail'),
    path('apply-coupon/', views.ApplyCouponView.as_view(), name='apply_coupon'),
]
