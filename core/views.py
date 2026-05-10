from django.views.generic import TemplateView, FormView, ListView
from products.models import Product, Category
from orders.models import Order
from django.db.models import Sum, Count
from django.utils import timezone
from datetime import timedelta
from django.contrib.auth.mixins import UserPassesTestMixin

class HomeView(TemplateView):
    template_name = 'core/home.html'

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context['featured_products'] = Product.objects.filter(is_featured=True, is_available=True)[:8]
        context['new_arrivals'] = Product.objects.filter(is_available=True).order_by('-created_at')[:8]
        context['categories'] = Category.objects.all()
        return context

class ContactView(TemplateView):
    template_name = 'core/contact.html'

class FAQView(TemplateView):
    template_name = 'core/faq.html'

class NewsletterView(TemplateView):
    template_name = 'core/home.html'

class AdminDashboardView(UserPassesTestMixin, TemplateView):
    template_name = 'core/admin_dashboard.html'

    def test_func(self):
        return self.request.user.is_staff

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        # Stats
        context['total_sales'] = Order.objects.filter(is_paid=True).aggregate(Sum('final_price'))['final_price__sum'] or 0
        context['total_orders'] = Order.objects.count()
        context['total_products'] = Product.objects.count()
        context['recent_orders'] = Order.objects.all().order_by('-created_at')[:5]
        
        # Chart Data (Last 7 days)
        today = timezone.now().date()
        labels = []
        sales_data = []
        for i in range(6, -1, -1):
            date = today - timedelta(days=i)
            labels.append(date.strftime('%b %d'))
            day_sales = Order.objects.filter(is_paid=True, created_at__date=date).aggregate(Sum('final_price'))['final_price__sum'] or 0
            sales_data.append(float(day_sales))
        
        context['chart_labels'] = labels
        context['chart_data'] = sales_data
        return context

