from django.urls import path
from . import views

app_name = 'core'

urlpatterns = [
    path('', views.HomeView.as_view(), name='home'),
    path('contact/', views.ContactView.as_view(), name='contact'),
    path('faq/', views.FAQView.as_view(), name='faq'),
    path('newsletter/', views.NewsletterView.as_view(), name='newsletter'),
    path('admin-dashboard/', views.AdminDashboardView.as_view(), name='admin_dashboard'),
]

