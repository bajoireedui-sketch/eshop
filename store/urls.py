from django.urls import path
from . import views

urlpatterns = [
    path('', views.home, name='home'),
    path('about/', views.about, name='about'),
    path('products/<int:pk>/', views.product_detail, name='product_detail'),
    path('images/<path:name>', views.product_image, name='product_image'),
]
