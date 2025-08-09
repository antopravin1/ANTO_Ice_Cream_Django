from django.contrib.auth.models import User
from django.contrib.auth.forms import UserCreationForm, UserChangeForm, SetPasswordForm
from django import forms
from Icecream_App.models import Profile


class SignUpForm(UserCreationForm):
    # pass
    username = forms.CharField(
        label="Name",
        max_length=100,
        widget=forms.TextInput(
            attrs={"class": "uname exampleFormControlInput1", "placeholder": "Name"}
        ),
    )
    email = forms.EmailField(
        label="Email",
        max_length=100,
        widget=forms.TextInput(
            attrs={
                "class": "email exampleFormControlInput1",
                "placeholder": "Email",
                "type": "email",
            }
        ),
    )
    first_name = forms.CharField(
        label="First Name",
        max_length=100,
        widget=forms.TextInput(
            attrs={
                "class": "fname exampleFormControlInput1",
                "placeholder": "First Name",
            }
        ),
    )
    last_name = forms.CharField(
        label="Last Name",
        max_length=100,
        widget=forms.TextInput(
            attrs={
                "class": "lname exampleFormControlInput1",
                "placeholder": "Last Name",
            }
        ),
    )
    password1 = forms.CharField(
        label="Password",
        max_length=100,
        widget=forms.TextInput(
            attrs={
                "class": "password1 exampleFormControlInput1",
                "placeholder": "Password",
                "type": "password",
            }
        ),
    )
    password2 = forms.CharField(
        label="Confirm Password",
        max_length=100,
        widget=forms.TextInput(
            attrs={
                "class": "password2 exampleFormControlInput1",
                "placeholder": "Confirm Password",
                "type": "password",
            }
        ),
    )

    class Meta:
        model = User
        fields = (
            "username",
            "email",
            "first_name",
            "last_name",
            "password1",
            "password2",
        )


class UpdateUserForm(UserChangeForm):
    # Hide Password stuff
    password = None
    # Get other fields
    email = forms.EmailField(
        label="Email",
        widget=forms.TextInput(
            attrs={
                "class": "email exampleFormControlInput1_e",
                "placeholder": "Email Address",
            }
        ),
        required=False,
    )
    first_name = forms.CharField(
        label="First Name",
        max_length=100,
        widget=forms.TextInput(
            attrs={"class": "fn exampleFormControlInput1_fn", "placeholder": "First Name"}
        ),
        required=False,
    )
    last_name = forms.CharField(
        label="Last Name",
        max_length=100,
        widget=forms.TextInput(
            attrs={"class": "ln exampleFormControlInput1_ln", "placeholder": "Last Name"}
        ),
        required=False,
    )

    class Meta:
        model = User
        fields = (
            "username",
            "first_name",
            "last_name",
            "email",
        )

    # If you don’t call super().__init__(), the base form (UserChangeForm) won’t be initialized properly, and
    #  you won't get Django’s built-in fields, validation, or data-handling behavior.
    def __init__(self, *args, **kwargs):
        super(UpdateUserForm, self).__init__(*args, **kwargs)
        self.fields["username"].widget.attrs["class"] = "exampleFormControlInput1_un"
        self.fields["username"].widget.attrs["placeholder"] = "User Name"
        self.fields["username"].label = "User Name"
        self.fields["username"].help_text = (
            # '<span class="form-text text-muted"><small>Required. 150 characters or fewer. Letters, digits and @/./+/-/_ only.</small></span>'
        )


class ChangePasswordForm(SetPasswordForm):
    class Meta:
        model = User
        fields = ["new_password1", "new_password2"]

    def __init__(self, *args, **kwargs):
        super(ChangePasswordForm, self).__init__(*args, **kwargs)
        self.fields["new_password1"].widget.attrs["class"] = "pass1"
        self.fields["new_password1"].widget.attrs["placeholder"] = "Password"
        self.fields["new_password1"].label = "New Password"
        self.fields["new_password1"].help_text = (
            # "<ul class=\"form-text text-muted small\"><li>Your password can't be too similar to your other personal information.</li><li>Your password must contain at least 8 characters.</li><li>Your password can't be a commonly used password.</li><li>Your password can't be entirely numeric.</li></ul>"
        )
        self.fields["new_password2"].widget.attrs["class"] = "pass2"
        self.fields["new_password2"].help_text = ()
        self.fields["new_password2"].widget.attrs["placeholder"] = "Conform Password"
        self.fields["new_password2"].label = "Conform Password"


class UserInfoForm(forms.ModelForm):

    phone = forms.CharField(
        label="Phone No",
        widget=forms.TextInput(attrs={"class": "phone ui", "placeholder": "Phone No"}),
        required=False,
    )

    address1 = forms.CharField(
        label="Address 1",
        widget=forms.TextInput(
            attrs={"class": "address ui", "placeholder": "Address 1"}
        ),
        required=False,
    )

    address2 = forms.CharField(
        label="Address 2",
        widget=forms.TextInput(
            attrs={"class": "address2 ui", "placeholder": "Address 2"}
        ),
        required=False,
    )

    city = forms.CharField(
        label="City",
        widget=forms.TextInput(attrs={"class": "city ui", "placeholder": "City"}),
        required=False,
    )

    state = forms.CharField(
        label="State",
        widget=forms.TextInput(attrs={"class": "state ui", "placeholder": "State"}),
        required=False,
    )

    zipcode = forms.CharField(
        label="Zipcode",
        widget=forms.TextInput(
            attrs={"class": "zipcode ui", "placeholder": "Zipcode"}
        ),
        required=False,
    )
    country = forms.CharField(
        label="Country",
        widget=forms.TextInput(
            attrs={"class": "country ui", "placeholder": "Country"}
        ),
        required=False,
    )

    class Meta:
        model = Profile
        fields = (
            "phone",
            "address1",
            "address2",
            "city",
            "state",
            "zipcode",
            "country",
        )
