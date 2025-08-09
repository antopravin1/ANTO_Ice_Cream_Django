# from Icecream_App.models import Product


# class Wishlist:
#     def __init__(self, request):
#         self.session = request.session
#         wish = self.session.get("session_key")
#         if "session_key" not in request.session:
#             wish = self.session["session_key"] = {}
#         self.wish = wish

#     def add(self, products, quantity):
#         product_id = str(products.id)
#         product_qty = quantity
#         if product_id in self.wish:
#             pass
#         else:
#             self.wish[product_id] = int(product_qty)
#         self.session.modified = True

#     def __len__(self):
#         return len(self.wish)

#     def get_product(self):
#         product_ids = self.wish.keys()
#         products = Product.objects.filter(id__in=product_ids)
#         return products

#     def get_quantity(self):
#         quantities = self.wish
#         return quantities
    
#     def delete(self,products):
#         product_id=str(products)
#         if product_id in self.cart:
#             del self.cart[product_id]
#         self.session.modified=True

#     # def update(self, products, quantity):
#     #     product_id = str(products)
#     #     product_qty = int(quantity)
#     #     ourcart = self.cart
#     #     ourcart[product_id] = product_qty
#     #     self.session.modified = True
#     #     thing = self.cart
#     #     return thing


from Icecream_App.models import Product

class Wishlist:
    def __init__(self, request):
        self.session = request.session
        wish = self.session.get("session_key_wishlist")
        if "session_key_wishlist" not in self.session:
            wish = self.session["session_key_wishlist"] = {}
        self.wish = wish

    def add(self, products, quantity=1):  # quantity optional
        product_id = str(products.id)
        if product_id not in self.wish:
            self.wish[product_id] = int(quantity)
        self.session.modified = True

    def __len__(self):
        return len(self.wish)

    def get_product(self):
        product_ids = self.wish.keys()
        products = Product.objects.filter(id__in=product_ids)
        return products

    def get_quantity(self):
        return self.wish

    def delete(self, products):
        product_id = str(products)
        if product_id in self.wish:
            del self.wish[product_id]
        self.session.modified = True
