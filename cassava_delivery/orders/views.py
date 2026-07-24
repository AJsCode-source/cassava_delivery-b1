from django.shortcuts import render, redirect, get_object_or_404
from django.contrib import messages
from products.models import Product
from .cart import Cart
from .forms import AddToCartForm, CheckoutForm
from .models import Order, OrderItem


def cart_add(request, product_id):
    product = get_object_or_404(Product, id=product_id, is_available=True)
    cart = Cart(request)
    if request.method == 'POST':
        form = AddToCartForm(request.POST)
        if form.is_valid():
            quantity = form.cleaned_data['quantity']
            cart.add(product, quantity)
            messages.success(request, f"Booked {quantity} {product.get_unit_display()} of {product.name}.")
    return redirect('orders:cart_detail')


def cart_update(request, product_id):
    if request.method == 'POST':
        quantity = request.POST.get('quantity', 1)
        Cart(request).update(product_id, quantity)
    return redirect('orders:cart_detail')


def cart_remove(request, product_id):
    Cart(request).remove(product_id)
    messages.info(request, "Item removed from your cart.")
    return redirect('orders:cart_detail')


def cart_detail(request):
    cart = Cart(request)
    return render(request, 'orders/cart.html', {'cart': cart})


def checkout(request):
    cart = Cart(request)
    if len(cart) == 0:
        messages.warning(request, "Your cart is empty. Book some cassava first.")
        return redirect('products:list')

    if request.method == 'POST':
        form = CheckoutForm(request.POST)
        if form.is_valid():
            order = Order.objects.create(
                customer_name=form.cleaned_data['customer_name'],
                phone=form.cleaned_data['phone'],
                email=form.cleaned_data['email'],
                delivery_address=form.cleaned_data['delivery_address'],
                delivery_notes=form.cleaned_data['delivery_notes'],
                delivery_fee=cart.get_delivery_fee(),
            )
            for entry in cart:
                product = entry['product']
                OrderItem.objects.create(
                    order=order,
                    product=product,
                    product_name=product.name,
                    unit=product.unit,
                    unit_price=product.price,
                    quantity=entry['quantity'],
                )
            order.recalculate_total()
            cart.clear()
            return redirect('orders:order_confirmation', order_id=order.id)
    else:
        form = CheckoutForm()

    return render(request, 'orders/checkout.html', {'form': form, 'cart': cart})


def order_confirmation(request, order_id):
    order = get_object_or_404(Order, id=order_id)
    return render(request, 'orders/order_confirmation.html', {'order': order})
