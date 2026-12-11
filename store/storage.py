from pathlib import PurePosixPath
from uuid import uuid4

from django.core.files.base import ContentFile
from django.core.files.storage import Storage
from django.urls import reverse
from PIL import Image

from .models import ProductImage


class ProductImageStorage(Storage):
    def _save(self, name, content):
        path = PurePosixPath(name)
        with Image.open(content) as image:
            extension = "jpg" if image.format == "JPEG" else image.format.lower()
        content.seek(0)
        key = str(path.with_name(f"{uuid4().hex}.{extension}"))
        ProductImage.objects.create(name=key, data=content.read())
        return key

    def _open(self, name, mode="rb"):
        return ContentFile(bytes(ProductImage.objects.get(pk=name).data), name=name)

    def exists(self, name):
        return ProductImage.objects.filter(pk=name).exists()

    def delete(self, name):
        ProductImage.objects.filter(pk=name).delete()

    def url(self, name):
        return reverse("product_image", kwargs={"name": name})
