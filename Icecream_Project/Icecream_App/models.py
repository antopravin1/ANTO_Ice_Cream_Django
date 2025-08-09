from django.db import models
from django.contrib.auth.models import User
from django.db.models.signals import (
    post_save,
)  # will automatically allows use another profil

# a signal that triggers a function after a model is saved (when a new user is created)
# create customer profile , extra fields for each user


# Create your models here.
class Product(models.Model):
    CATEGORY_CHOICES = [
        ("home", "home"),
        ("topflavour", "topflavour"),
        ("moreproduct", "moreproduct"),
        ("softcone", "softcone"),
        ("bucket", "bucket"),
        ("chocobar", "chocobar"),
        ("icecake", "icecake"),
    ]

    name = models.CharField(max_length=100)
    price = models.DecimalField(default=0, max_digits=6, decimal_places=2)
    description = models.CharField(max_length=250, default="", blank=True, null=True)
    image = models.ImageField(upload_to="uploads/producy/")
    is_sale = models.BooleanField(default=False)
    sale_price = models.DecimalField(default=0, decimal_places=2, max_digits=6)
    category = models.CharField(max_length=20, choices=CATEGORY_CHOICES, default="home")

    # is_enabled = models.BooleanField(default=True)

    # Add this field to mark product availability
    is_available = models.BooleanField(default=True)

    def __str__(self):
        return self.name


class Profile(models.Model):
    # If the User is deleted, the profile is deleted
    # onetone - ensures each user has only one profile
    user = models.OneToOneField(User, on_delete=models.CASCADE)
    date_modified = models.DateTimeField(
        User, auto_now=True
    )  # not needed just for handy purpose
    phone = models.CharField(max_length=20, blank=True)
    address1 = models.CharField(max_length=200, blank=True)
    address2 = models.CharField(max_length=200, blank=True)
    city = models.CharField(max_length=200, blank=True)
    state = models.CharField(max_length=200, blank=True)
    zipcode = models.CharField(max_length=200, blank=True)
    country = models.CharField(max_length=200, blank=True)
    # for cart persistance
    old_cart = models.CharField(max_length=200, blank=True, null=True)

    # Makes it easier to identify profile objects in the admin site

    def __str__(self):
        return self.user.username


# create a user profile by default when user signs up
# sender - model that triggered the signal  User
# instance - The object that was saved  User object for "john"
# created - True if object is newly created True when John register
# **kwargs - Extra key info, Even if you don’t use them, it’s a best practice to include **kwargs to avoid errors.


def create_profile(
    sender, instance, created, **kwargs
):  # will automatically create instance
    if created:
        # So whenever a User is created, a Profile is also created automatically.
        user_profile = Profile(user=instance)
        user_profile.save()


# Connects the create_profile function to User model’s post_save signal.
post_save.connect(create_profile, sender=User)
