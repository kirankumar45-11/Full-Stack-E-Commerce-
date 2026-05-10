import razorpay
from django.conf import settings
from django.shortcuts import render, redirect, get_object_or_404
from django.views.generic import TemplateView, View
from orders.models import Order
from .models import PaymentTransaction
from django.views.decorators.csrf import csrf_exempt
from django.utils.decorators import method_decorator

client = razorpay.Client(auth=(settings.RAZORPAY_KEY_ID, settings.RAZORPAY_KEY_SECRET))

class InitiatePaymentView(View):
    def get(self, request, order_id):
        order = get_object_or_404(Order, id=order_id, user=request.user)
        
        # Create Razorpay Order
        amount_in_paise = int(order.final_price * 100)
        razorpay_order = client.order.create({
            "amount": amount_in_paise,
            "currency": "INR",
            "payment_capture": "1"
        })
        
        # Save Transaction
        transaction, created = PaymentTransaction.objects.get_or_create(
            order=order,
            defaults={
                'razorpay_order_id': razorpay_order['id'],
                'amount': order.final_price
            }
        )
        if not created:
            transaction.razorpay_order_id = razorpay_order['id']
            transaction.save()

        context = {
            'order': order,
            'razorpay_order_id': razorpay_order['id'],
            'razorpay_merchant_key': settings.RAZORPAY_KEY_ID,
            'amount': amount_in_paise,
            'currency': 'INR',
            'callback_url': request.build_absolute_uri('/payments/verify-payment/'),
        }
        return render(request, 'payments/payment_initiate.html', context)

@method_decorator(csrf_exempt, name='dispatch')
class VerifyPaymentView(View):
    def post(self, request):
        data = request.POST
        
        params_dict = {
            'razorpay_order_id': data.get('razorpay_order_id'),
            'razorpay_payment_id': data.get('razorpay_payment_id'),
            'razorpay_signature': data.get('razorpay_signature')
        }

        try:
            client.utility.verify_payment_signature(params_dict)
            transaction = PaymentTransaction.objects.get(razorpay_order_id=data.get('razorpay_order_id'))
            transaction.razorpay_payment_id = data.get('razorpay_payment_id')
            transaction.razorpay_signature = data.get('razorpay_signature')
            transaction.status = 'Success'
            transaction.save()

            order = transaction.order
            order.is_paid = True
            order.payment_id = data.get('razorpay_payment_id')
            order.status = 'Processing'
            order.save()

            return redirect('payments:payment_success')
        except Exception as e:
            return redirect('payments:payment_failed')

class PaymentSuccessView(TemplateView):
    template_name = 'payments/payment_success.html'

class PaymentFailedView(TemplateView):
    template_name = 'payments/payment_failed.html'

