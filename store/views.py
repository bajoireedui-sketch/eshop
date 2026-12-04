from django.shortcuts import render

from .models import Product


def home(request):
    products = Product.objects.select_related("category").order_by("name", "pk")
    return render(request, "home.html", {"products": products})
