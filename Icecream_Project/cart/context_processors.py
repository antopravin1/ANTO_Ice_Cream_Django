from .cart import Cart
from .wishlist import Wishlist


def cart(request):
    return {'cart' : Cart(request)}

def wish(request):
    return {'wish' : Wishlist(request)}