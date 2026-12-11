from django.shortcuts import render

from .models import Product


CATALOG_IMAGES = {
    "Samsung Galaxy S23 Ultra": "store/samsung-galaxy-s23-ultra.jpg",
    "Apple iPhone 17 Pro 256GB": "store/iphone-17-pro.webp",
    "Apple iMac 24-inch": "store/imac-24.webp",
    "Lenovo ThinkPad T14 Gen 6": "store/thinkpad-t14-gen-6.webp",
}


def home(request):
    products = Product.objects.select_related("category").order_by("name", "pk")
    for product in products:
        product.catalog_image = CATALOG_IMAGES.get(product.name)
    return render(request, "home.html", {"products": products})


def about(request):
    return render(request, "about.html")
