from django import forms
from django.contrib import admin

from .models import Category, Customer, Order, Product


class CustomerAdminForm(forms.ModelForm):
    new_password = forms.CharField(
        label="Password",
        required=False,
        strip=False,
        widget=forms.PasswordInput,
        help_text="Leave blank when editing to keep the current password.",
    )

    class Meta:
        model = Customer
        fields = ("first_name", "last_name", "email", "phone", "new_password")

    def clean_new_password(self):
        password = self.cleaned_data["new_password"]
        if self.instance._state.adding and not password:
            raise forms.ValidationError("Enter a password for the new customer.")
        return password

    def save(self, commit=True):
        password = self.cleaned_data.get("new_password")
        if password:
            self.instance.set_password(password)
        return super().save(commit=commit)


class CustomerAdmin(admin.ModelAdmin):
    form = CustomerAdminForm


class ProductAdminForm(forms.ModelForm):
    class Meta:
        model = Product
        fields = "__all__"

    def clean_image(self):
        image = self.cleaned_data["image"]
        if "image" in self.changed_data and image:
            if image.image.format not in {"JPEG", "PNG", "WEBP", "GIF", "AVIF"}:
                raise forms.ValidationError("JPEG, PNG, WebP, GIF эсвэл AVIF зураг оруулна уу.")
            if image.size > 2 * 1024 * 1024:
                raise forms.ValidationError("Зургийн хэмжээ 2 МБ-аас ихгүй байна.")
        return image


admin.site.register(Category)
admin.site.register(Customer, CustomerAdmin)
admin.site.register(Order)
@admin.register(Product)
class ProductAdmin(admin.ModelAdmin):
    form = ProductAdminForm
