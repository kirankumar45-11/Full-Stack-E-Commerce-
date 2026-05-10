from django.urls import path
from . import views

app_name = 'payments'

urlpatterns = [
    path('initiate-payment/<int:order_id>/', views.InitiatePaymentView.as_view(), name='initiate_payment'),
    path('verify-payment/', views.VerifyPaymentView.as_view(), name='verify_payment'),
    path('payment-success/', views.PaymentSuccessView.as_view(), name='payment_success'),
    path('payment-failed/', views.PaymentFailedView.as_view(), name='payment_failed'),
]
