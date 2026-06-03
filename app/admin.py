from django.contrib import admin
from app.models import Brand, Category, Product

@admin.register(Brand)
class BrandModelAdmin(admin.ModelAdmin):
    list_display = ['name']


@admin.register(Category)
class CategoryModelAdmin(admin.ModelAdmin):
    list_display = ['name']


@admin.register(Product)
class CategoryModelAdmin(admin.ModelAdmin):
    list_display = ['name', 'brand', 'category']