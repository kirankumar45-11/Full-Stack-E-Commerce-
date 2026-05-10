from .models import Cart

def cart(request):
    cart_obj = None
    if request.user.is_authenticated:
        cart_obj, created = Cart.objects.get_or_create(user=request.user)
    else:
        session_id = request.session.session_key
        if not session_id:
            request.session.create()
            session_id = request.session.session_key
        cart_obj, created = Cart.objects.get_or_create(session_id=session_id)
    
    return {
        'cart': cart_obj
    }
