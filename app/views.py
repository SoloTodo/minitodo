from django.shortcuts import render
from django.http import JsonResponse
from app.models import Product
from django.db.models import Min
from pympler import asizeof

def list(request):
    products = Product.objects\
        .filter(publication__isnull=False)\
        .annotate(best_price=Min('publication__price'))\
        .order_by('best_price')
        #.prefetch_related('category')\
        #.only('name', 'category__name')\

    category_id = request.GET.get('category')

    if category_id:
        products = products.filter(category=category_id)

    products = products[:100]

    print(f'{asizeof.asizeof(products) / 1024} MB')

    json_response = []
    for product in products:
        json_response.append({
            "name": product.name,
            "category": str(product.category),
            "best_price": product.best_price
        })

    print(f'{asizeof.asizeof(products) / 1024} MB')


    return JsonResponse({
        "count": products.count(),
        "result": json_response
    })
