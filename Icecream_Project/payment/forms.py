from django import forms
from payment.models import ShippingAddress


class ShippingForm(forms.ModelForm):
    shipping_full_name = forms.CharField(
        label="Full Name",
        widget=forms.TextInput(
            attrs={"class": "sfname si", "placeholder": "Full Name"}
        ),
        required=True,
    )
    shipping_email = forms.EmailField(
        label="Email",
        widget=forms.TextInput(
            attrs={"class": "semail si", "placeholder": "Email Address"}
        ),
        required=True,
    )
    shipping_phone_no = forms.IntegerField(
        label="Phone No",
        widget=forms.NumberInput(
            attrs={"class": "spno si", "placeholder": "Phone No"}
        ),
        required=True,
    )
    shipping_address1 = forms.CharField(
        label="Address 1",
        widget=forms.TextInput(
            attrs={"class": "saddress1 si", "placeholder": "Address 1"}
        ),
        required=True,
    )
    shipping_address2 = forms.CharField(
        label="Address 2",
        widget=forms.TextInput(
            attrs={"class": "saddress2 si", "placeholder": "Address 2"}
        ),
        required=False,
    )
    shipping_city = forms.CharField(
        label="City",
        widget=forms.TextInput(attrs={"class": "scity si", "placeholder": "City"}),
        required=True,
    )
    shipping_state = forms.CharField(
        label="State",
        widget=forms.TextInput(attrs={"class": "sstate si", "placeholder": "State"}),
        required=False,
    )
    shipping_zipcode = forms.IntegerField(
        label="Zipcode",
        widget=forms.NumberInput(
            attrs={"class": "szipcode si", "placeholder": "Zipcode"}
        ),
        required=False,
    )
    shipping_country = forms.CharField(
        label="Country",
        widget=forms.TextInput(
            attrs={"class": "scountry si", "placeholder": "Country"}
        ),
        required=True,
    )

    class Meta:
        model = ShippingAddress
        fields = [
            "shipping_full_name",
            "shipping_email",
            "shipping_phone_no",
            "shipping_address1",
            "shipping_address2",
            "shipping_city",
            "shipping_state",
            "shipping_zipcode",
            "shipping_country",
        ]

        exclude = [
            "user",
        ]  # user model is not needed


class PaymentForm(forms.Form):
    card_name = forms.CharField(
        label="",
        widget=forms.TextInput(
            attrs={"class": "form-control", "placeholder": "Name On Card"}
        ),
        required=True,
    )
    card_number = forms.CharField(
        label="",
        widget=forms.TextInput(
            attrs={"class": "form-control", "placeholder": "Card Number"}
        ),
        required=True,
    )
    card_exp_date = forms.CharField(
        label="",
        widget=forms.TextInput(
            attrs={"class": "form-control", "placeholder": "Expiration Date"}
        ),
        required=True,
    )
    card_cvv_number = forms.CharField(
        label="",
        widget=forms.TextInput(
            attrs={"class": "form-control", "placeholder": "CVV Code"}
        ),
        required=True,
    )
    card_address1 = forms.CharField(
        label="",
        widget=forms.TextInput(
            attrs={"class": "form-control", "placeholder": "Billing Address 1"}
        ),
        required=True,
    )
    card_address2 = forms.CharField(
        label="",
        widget=forms.TextInput(
            attrs={"class": "form-control", "placeholder": "Billing Address 2"}
        ),
        required=False,
    )
    card_city = forms.CharField(
        label="",
        widget=forms.TextInput(
            attrs={"class": "form-control", "placeholder": "Billing City"}
        ),
        required=True,
    )
    card_state = forms.CharField(
        label="",
        widget=forms.TextInput(
            attrs={"class": "form-control", "placeholder": "Billing State"}
        ),
        required=True,
    )
    card_zipcode = forms.CharField(
        label="",
        widget=forms.TextInput(
            attrs={"class": "form-control", "placeholder": "Billing Zipcode"}
        ),
        required=True,
    )
    card_country = forms.CharField(
        label="",
        widget=forms.TextInput(
            attrs={"class": "form-control", "placeholder": "Billing Country"}
        ),
        required=True,
    )
