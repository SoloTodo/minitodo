from django.shortcuts import render
from django.http import JsonResponse
from app.models import Product

def list(request):
    products = Product.objects.filter(category=1).order_by('best_price')

    count = products.count()

    json_response = []
    for product in products[:100]:
        json_response.append({
            "name": product.name,
            "brand": str(product.brand),
            "category": str(product.category),
            "best_price": product.best_price
        })


    return JsonResponse({
        "count": count,
        "result": json_response
    })
