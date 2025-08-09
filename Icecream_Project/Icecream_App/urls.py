from django.urls import path
from Icecream_App import views

urlpatterns = [
    path("", views.home, name="home"),
    path("about/", views.about, name="about"),
    path("login/", views.login_user, name="login"),
    path("register/", views.register, name="register"),
    # path('cart/', views.cart, name='cart'),
    # path('wishlist/', views.wishlist, name='wishlist'),
    path("details/<int:pk>", views.details, name="details"),
    path("moreproduct/", views.moreproduct, name="moreproduct"),
    path("top_flavour/", views.top_flavour, name="top_flavour"),
    path("logout/", views.logout_user, name="logout"),
    path("softcone/", views.softcone, name="softcone"),
    path("bucket/", views.buckets, name="buckets"),
    path("chocobar/", views.chocobar, name="chocobar"),
    path("icecake/", views.icecake, name="icecake"),
    path("update_user/", views.update_user, name="update_user"),
    path("update_password/", views.update_password, name="update_password"),
    path("verify-otp/", views.verify_otp, name="verify_otp"),
    path('update_info/', views.update_info, name='update_info'),
    path('search/',views.search,name='search'),
]
