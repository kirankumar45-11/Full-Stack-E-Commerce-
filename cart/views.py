from django.views.generic import TemplateView, View, ListView
from django.shortcuts import redirect, get_object_or_404
from django.contrib import messages
from .models import Cart, CartItem, Wishlist
from products.models import Product
from django.contrib.auth.mixins import LoginRequiredMixin


class CartDetailView(TemplateView):
    template_name = 'cart/cart_detail.html'

class AddToCartView(View):
    def post(self, request, product_id):
        product = get_object_or_404(Product, id=product_id)
        quantity = int(request.POST.get('quantity', 1))
        
        if request.user.is_authenticated:
            cart, created = Cart.objects.get_or_create(user=request.user)
        else:
            session_id = request.session.session_key
            if not session_id:
                request.session.create()
                session_id = request.session.session_key
            cart, created = Cart.objects.get_or_create(session_id=session_id)
        
        cart_item, item_created = CartItem.objects.get_or_create(cart=cart, product=product)
        if not item_created:
            cart_item.quantity += quantity
        else:
            cart_item.quantity = quantity
        cart_item.save()
        
        messages.success(request, f"{product.name} added to cart.")
        return redirect('cart:cart_detail')

class RemoveFromCartView(View):
    def post(self, request, item_id):
        item = get_object_or_404(CartItem, id=item_id)
        item.delete()
        messages.success(request, "Item removed from cart.")
        return redirect('cart:cart_detail')

class UpdateCartQuantityView(View):
    def post(self, request, item_id):
        item = get_object_or_404(CartItem, id=item_id)
        action = request.POST.get('action')
        if action == 'increase':
            item.quantity += 1
        elif action == 'decrease' and item.quantity > 1:
            item.quantity -= 1
        item.save()
        return redirect('cart:cart_detail')

class WishlistView(LoginRequiredMixin, ListView):
    model = Product
    template_name = 'cart/wishlist.html'
    context_object_name = 'products'

    def get_queryset(self):
        wishlist, created = Wishlist.objects.get_or_create(user=self.request.user)
        return wishlist.products.all()

class ToggleWishlistView(LoginRequiredMixin, View):
    def post(self, request, product_id):
        product = get_object_or_404(Product, id=product_id)
        wishlist, created = Wishlist.objects.get_or_create(user=request.user)
        if product in wishlist.products.all():
            wishlist.products.remove(product)
            messages.info(request, f"{product.name} removed from wishlist.")
        else:
            wishlist.products.add(product)
            messages.success(request, f"{product.name} added to wishlist.")
        return redirect(request.META.get('HTTP_REFERER', 'products:product_list'))

