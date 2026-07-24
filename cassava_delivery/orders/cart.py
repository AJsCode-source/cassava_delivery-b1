from decimal import Decimal
from django.conf import settings
from products.models import Product

CART_SESSION_KEY = 'cart'


class Cart:
    """A simple session-backed cart. No login required to book cassava."""

    def __init__(self, request):
        self.session = request.session
        cart = self.session.get(CART_SESSION_KEY)
        if cart is None:
            cart = self.session[CART_SESSION_KEY] = {}
        self.cart = cart

    def add(self, product, quantity):
        product_id = str(product.id)
        quantity = max(int(quantity), product.min_order_qty)
        if product_id in self.cart:
            self.cart[product_id]['quantity'] = quantity
        else:
            self.cart[product_id] = {'quantity': quantity}
        self.save()

    def update(self, product_id, quantity):
        product_id = str(product_id)
        if product_id in self.cart:
            self.cart[product_id]['quantity'] = max(int(quantity), 1)
            self.save()

    def remove(self, product_id):
        product_id = str(product_id)
        if product_id in self.cart:
            del self.cart[product_id]
            self.save()

    def clear(self):
        self.session[CART_SESSION_KEY] = {}
        self.save()

    def save(self):
        self.session[CART_SESSION_KEY] = self.cart
        self.session.modified = True

    def __iter__(self):
        product_ids = self.cart.keys()
        products = Product.objects.filter(id__in=product_ids)
        products_map = {str(p.id): p for p in products}
        for product_id, item in self.cart.items():
            product = products_map.get(product_id)
            if not product:
                continue
            quantity = item['quantity']
            yield {
                'product': product,
                'quantity': quantity,
                'line_total': product.price * quantity,
            }

    def __len__(self):
        return sum(item['quantity'] for item in self.cart.values())

    def get_subtotal(self):
        return sum((entry['line_total'] for entry in self), Decimal('0'))

    def get_delivery_fee(self):
        return Decimal(settings.DELIVERY_FEE) if len(self) > 0 else Decimal('0')

    def get_total(self):
        return self.get_subtotal() + self.get_delivery_fee()
