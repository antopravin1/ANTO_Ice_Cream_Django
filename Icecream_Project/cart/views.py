import json
from django.http import JsonResponse
from django.shortcuts import get_object_or_404, render
from Icecream_App.models import Product, Profile
from django.contrib import messages
from .cart import Cart
from .wishlist import Wishlist


def cart_summary(request):
    cart = Cart(request)
    cart_products = cart.get_prods()
    quantities = cart.get_quants()
    totals = cart.cart_total()
    return render(
        request,
        "cart_summary.html",
        {"cart_products": cart_products, "quantities": quantities, "totals": totals},
    )
    


def cart_add(request):
    cart = Cart(request)
    if request.POST.get("action") == "post":
        product_id = int(request.POST.get("product_id"))
        product_qty = int(request.POST.get("product_qty"))
        product = get_object_or_404(Product, id=product_id)
        cart.add(products=product, quantity=product_qty)
        cart_quantity = cart.__len__()
        response = JsonResponse({"qty": cart_quantity})
        messages.success(request, ("product added to the cart"))
        return response


def cart_update(request):
    cart = Cart(request)
    if request.POST.get("action") == "post":
        product_id = int(request.POST.get("product_id"))
        product_qty = int(request.POST.get("product_qty"))
        cart.update(products=product_id, quantity=product_qty)
        response = JsonResponse({"qty": product_qty})
        messages.success(request, ("Upadate Success..."))
        return response


def cart_delete(request):
    cart = Cart(request)
    if request.POST.get("action") == "post":
        product_id = int(request.POST.get("product_id"))
        cart.delete(products=product_id)
        response = JsonResponse({"qty": product_id})
        messages.success(request, ("Delete Success..."))
        return response
    
    
    
    

# wishlist

def wishlist(request):
    wish = Wishlist(request)
    wish_products = wish.get_product()
    quantities = wish.get_quantity()
    return render(
        request,
        "wishlist.html",
        {"wish_products": wish_products, "quantities": quantities,}
    )


def wishlist_add(request):
    wish = Wishlist(request)
    if request.POST.get("action") == "post":
        product_id = int(request.POST.get("product_id"))
        product_qty = int(request.POST.get("product_qty"))
        product = get_object_or_404(Product, id=product_id)
        wish.add(products=product, quantity=product_qty)
        wish_quantity = wish.__len__()
        response = JsonResponse({"qty": wish_quantity})
        messages.success(request, ("Add Wishlist"))
        return response
    
    
def wishlist_update(request):
    wish = Wishlist(request)
    if request.POST.get("action") == "post":
        product_id = int(request.POST.get("product_id"))
        product_qty = int(request.POST.get("product_qty"))
        wish.update(products=product_id, quantity=product_qty)
        response = JsonResponse({"qty": product_qty})
        messages.success(request, ("Upadate Success..."))
        return response


def wishlist_delete(request):
    wish = Wishlist(request)
    if request.POST.get("action") == "post":
        product_id = int(request.POST.get("product_id"))
        wish.delete(products=product_id)
        response = JsonResponse({"qty": product_id})
        messages.success(request, ("Delete Success..."))
        return response
    