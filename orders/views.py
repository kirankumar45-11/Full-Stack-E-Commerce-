from django.views.generic import TemplateView, ListView, DetailView, FormView, View

from django.shortcuts import redirect, get_object_or_404
from django.contrib import messages
from .models import Order, OrderItem, Coupon
from .forms import CheckoutForm
from cart.models import Cart
from django.contrib.auth.mixins import LoginRequiredMixin
from django.urls import reverse

class CheckoutView(LoginRequiredMixin, FormView):
    template_name = 'orders/checkout.html'
    form_class = CheckoutForm

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context['cart'] = Cart.objects.get(user=self.request.user)
        return context

    def form_valid(self, form):
        cart = Cart.objects.get(user=self.request.user)
        if cart.items.count() == 0:
            messages.error(self.request, "Your cart is empty.")
            return redirect('cart:cart_detail')
        
        order = form.save(commit=False)
        order.user = self.request.user
        order.total_price = cart.total_price
        order.final_price = cart.total_price # For now, handle coupons later
        order.save()

        for item in cart.items.all():
            OrderItem.objects.create(
                order=order,
                product=item.product,
                price=item.product.get_price,
                quantity=item.quantity
            )
        
        # Clear cart
        cart.items.all().delete()
        
        return redirect(reverse('payments:initiate_payment', kwargs={'order_id': order.id}))

class OrderHistoryView(LoginRequiredMixin, ListView):
    model = Order
    template_name = 'orders/order_history.html'
    context_object_name = 'orders'

    def get_queryset(self):
        return Order.objects.filter(user=self.request.user).order_by('-created_at')

class OrderDetailView(LoginRequiredMixin, DetailView):
    model = Order
    template_name = 'orders/order_detail.html'
    context_object_name = 'order'

class ApplyCouponView(LoginRequiredMixin, View):
    def post(self, request):
        code = request.POST.get('code')
        # Implement coupon logic here
        return redirect('orders:checkout')

