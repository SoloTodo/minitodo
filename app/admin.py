from django.contrib import admin
from app.models import Category, Product, Publication

@admin.register(Publication)
class PublicationModelAdmin(admin.ModelAdmin):
    list_display = ['product', 'store_name', 'price']


@admin.register(Category)
class CategoryModelAdmin(admin.ModelAdmin):
    list_display = ['name']


@admin.register(Product)
class ProductModelAdmin(admin.ModelAdmin):
    list_display = ['name', 'category']