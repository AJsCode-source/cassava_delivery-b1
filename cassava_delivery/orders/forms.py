from django import forms


class AddToCartForm(forms.Form):
    quantity = forms.IntegerField(min_value=1, initial=1)


class CheckoutForm(forms.Form):
    customer_name = forms.CharField(max_length=150, label="Full name")
    phone = forms.CharField(max_length=30, label="Phone number")
    email = forms.EmailField(required=False, label="Email (optional)")
    delivery_address = forms.CharField(widget=forms.Textarea(attrs={'rows': 3}), label="Delivery address")
    delivery_notes = forms.CharField(widget=forms.Textarea(attrs={'rows': 2}), required=False,
                                      label="Notes for the driver (optional)")
