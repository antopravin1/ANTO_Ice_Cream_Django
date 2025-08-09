import json
from django.shortcuts import redirect, render
from django.http import HttpResponse
from cart.cart import Cart
from .models import Product, Profile
from django.contrib.auth import authenticate, login, logout
from Icecream_App.forms import (
    ChangePasswordForm,
    SignUpForm,
    UpdateUserForm,
    UserInfoForm,
)
from django.contrib import messages
from django.contrib.auth.models import User
import random
from django.core.mail import send_mail
from Icecream_Project import settings

from payment.forms import ShippingForm
from payment.models import ShippingAddress
from django.db.models import Q


def home(request):
    # products =Product.objects.all()
    products = Product.objects.filter(category="home")
    return render(request, "home.html", {"products": products})


def about(request):
    return render(request, "about.html")


# def cart(request):
#     return render(request, "cart.html")


def details(request, pk):
    products = Product.objects.get(id=pk)
    return render(request, "details.html", {"products": products})


# def wishlist(request):
#     return render(request, "wishlist.html")


def moreproduct(request):
    # products =Product.objects.all()
    moreproducts = Product.objects.all()
    return render(request, "moreproduct.html", {"products": moreproducts})


def top_flavour(request):
    topflavour_products = Product.objects.filter(category="topflavour")
    return render(request, "top_flavour.html", {"products": topflavour_products})


# Create your views here.
def register(request):
    form = SignUpForm(request.POST or None)
    if request.method == "POST" and form.is_valid():
        form.save()
        messages.success(request, "Registeration Successfull...")
        return redirect("login")
    return render(request, "register.html", {"form": form})


def login_user(request):
    if request.method == "POST":
        username = request.POST["username"]  # username - login page name in the form.
        password = request.POST["password"]
        user = authenticate(request, username=username, password=password)
        if user is not None:  # If a user was found
            # Generate OTP
            otp = random.randint(100000, 999999)
            request.session["otp"] = str(otp)
            request.session["username"] = username  # Save for verification
            # Send OTP to user's email
            send_mail(
                subject="Your OTP Code",
                message=f"Your OTP is: {otp}",
                from_email=settings.EMAIL_HOST_USER,
                recipient_list=[user.email],
                fail_silently=False,
            )
            return render(request, "otp_verify.html", {"username": username})
        else:
            messages.success(request, ("There was an error, please try again..."))
            return redirect("login")

    else:
        return render(request, "login.html", {})


def logout_user(request):
    logout(request)
    messages.success(request, ("You Have Be Logout Success..."))
    return redirect("home")


def softcone(request):
    product = Product.objects.filter(category="softcone")
    return render(request, "softcone.html", {"products": product})


def buckets(request):
    product = Product.objects.filter(category="bucket")
    return render(request, "buckets.html", {"products": product})


def chocobar(request):
    product = Product.objects.filter(category="chocobar")
    return render(request, "chocobar.html", {"products": product})


def icecake(request):
    product = Product.objects.filter(category="icecake")
    return render(request, "icecake.html", {"products": product})


def update_user(request):
    if request.user.is_authenticated:
        current_user = User.objects.get(
            id=request.user.id
        )  # gets the current user logged in, Used to update only that user's information.
        user_form = UpdateUserForm(
            request.POST or None, instance=current_user
        )  # posting &fill edit out or send that to the current user
        if user_form.is_valid():
            user_form.save()
            login(request, current_user)
            messages.success(request, "User Has Been Updated!!")
            return redirect("update_user")
        return render(request, "update_user.html", {"user_form": user_form})
    else:
        messages.success(request, "You Must Be Logged In To Access That Page!!")
        return redirect("login")


def update_password(request):
    if request.user.is_authenticated:
        current_user = request.user
        # Did they fill out the form
        if request.method == "POST":
            # dfg
            form = ChangePasswordForm(current_user, request.POST)
            # if the form is valid
            if form.is_valid():
                form.save()
                messages.success(request, "Your Password Has Been Updated...")
                login(request, current_user)
                return redirect("update_user")
            else:
                for error in list(form.errors.values()):
                    messages.error(request, error)
                    return redirect("update_password")
        else:
            form = ChangePasswordForm(current_user)
            return render(request, "update_password.html", {"form": form})
    else:
        messages.success(request, "You Must Be Logged In To View That Page...")
        return redirect("login")


def verify_otp(request):
    if request.method == "POST":
        entered_otp = request.POST.get("otp")
        username = request.POST.get("username")
        if entered_otp == request.session.get("otp"):
            user = User.objects.get(username=username)
            login(request, user)
            # Do some shopping cart stuff
            current_user = Profile.objects.get(user__id=request.user.id)
            # Get their saved cart from database
            saved_cart = current_user.old_cart
            # Convert database string to python dictionary
            if saved_cart:
                # Convert to dictionary using JSON
                converted_cart = json.loads(saved_cart)
                # Add the loaded cart dictionary to our session
                # Get the cart
                cart = Cart(request)
                # Loop thru the cart and add the items from the database
                for key, value in converted_cart.items():
                    cart.db_add(product=key, quantity=value)
            # shopping ends
            messages.success(request, "OTP verified. You are now logged in.")
            return redirect("home")
        else:
            messages.error(request, "Invalid OTP.")
            return render(request, "otp_verify.html", {"username": username})
    return redirect("login")


def update_info(request):
    if request.user.is_authenticated:
        # Get Current User
        current_user = Profile.objects.get(user__id=request.user.id)
        # Get Current User's Shipping Info
        shipping_user = ShippingAddress.objects.get(user__id=request.user.id)
        # Get original User Form
        form = UserInfoForm(request.POST or None, instance=current_user)
        # Get User's Shipping Form
        shipping_form = ShippingForm(request.POST or None, instance=shipping_user)
        if form.is_valid() and shipping_form.is_valid():
            # Save original form
            form.save()
            # Save shipping form
            shipping_form.save()
            messages.success(request, "Your Info Has Been Updated!!")
            return redirect("home")
        # return render(request, "update_info.html", {"form": form})
        return render(
            request, "update_info.html", {"form": form, "shipping_form": shipping_form}
        )
    else:
        messages.success(request, "You Must Be Logged In To Access That Page!!")
        return redirect("home")


def search(request):
    # Determine if they filled out the form
    if request.method == "POST":
        searched = request.POST["searched"]  # to get the serached name in html
        # Query The Products DB Model
        searched = Product.objects.filter(
            Q(name__icontains=searched)
        )
        # searched = Product.objects.filter(
        #     Q(name__icontains=searched) | Q(description__icontains=searched)
        # )
        # Test for null
        if not searched:
            messages.success(request, "That Product Does Not Exist...Please try Again.")
            return render(request, "search.html", {})
        else:
            return render(request, "search.html", {"searched": searched})
    else:
        return render(request, "search.html", {})
