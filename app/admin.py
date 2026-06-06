from django.contrib import admin
from app.models import Category, Product

@admin.register(Category)
class CategoryModelAdmin(admin.ModelAdmin):
    list_display = ['name']


@admin.register(Product)
class ProductModelAdmin(admin.ModelAdmin):
    list_display = ['name', 'category']