from django.conf import settings
from orders.cart import Cart


def site_context(request):
    return {
        'cart_count': len(Cart(request)),
        'company_name': settings.COMPANY_NAME,
        'company_phone': settings.COMPANY_PHONE,
        'company_email': settings.COMPANY_EMAIL,
        'company_address': settings.COMPANY_ADDRESS,
    }
