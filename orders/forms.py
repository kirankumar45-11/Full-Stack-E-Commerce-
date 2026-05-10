from django import forms

from .models import Order

class CheckoutForm(forms.ModelForm):
    class Meta:
        model = Order
        fields = ['first_name', 'last_name', 'email', 'phone', 'address', 'city', 'country', 'zip_code']
        widgets = {
            'address': forms.Textarea(attrs={'rows': 3}),
        }
