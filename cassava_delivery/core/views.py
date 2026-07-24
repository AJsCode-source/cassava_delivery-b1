from django.shortcuts import render, redirect
from django.contrib import messages
from products.models import Product
from .forms import ContactForm


def home(request):
    featured_products = Product.objects.filter(is_available=True)[:3]
    return render(request, 'core/home.html', {'featured_products': featured_products})


def about(request):
    return render(request, 'core/about.html')


def contact(request):
    if request.method == 'POST':
        form = ContactForm(request.POST)
        if form.is_valid():
            form.save()
            messages.success(request, "Thanks for reaching out — our team will call you back shortly.")
            return redirect('core:contact')
    else:
        form = ContactForm()
    return render(request, 'core/contact.html', {'form': form})
