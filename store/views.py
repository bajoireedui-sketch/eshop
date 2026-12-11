from mimetypes import guess_type

from django.http import HttpResponse
from django.shortcuts import get_object_or_404, render

from .models import Product, ProductImage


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


def product_detail(request, pk):
    product = get_object_or_404(Product.objects.select_related("category"), pk=pk)
    product.catalog_image = CATALOG_IMAGES.get(product.name)
    return render(request, "product_detail.html", {"product": product})


def product_image(request, name):
    photo = get_object_or_404(ProductImage, pk=name)
    content_type = guess_type(name)[0]
    if content_type not in {"image/jpeg", "image/png", "image/webp", "image/gif", "image/avif"}:
        content_type = "application/octet-stream"
    return HttpResponse(bytes(photo.data), content_type=content_type, headers={
        "Cache-Control": "public, max-age=31536000, immutable",
        "X-Content-Type-Options": "nosniff",
    })
