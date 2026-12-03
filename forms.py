from django import forms
from django.core.validators import RegexValidator


class CheckoutForm(forms.Form):
    address = forms.CharField(widget=forms.Textarea(attrs={"rows": 3}))
    phone = forms.CharField(validators=[RegexValidator(r"^[0-9]{10}$", "Enter a 10 digit number.")])
