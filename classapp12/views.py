from django.http import JsonResponse

def product_list(request):
    products = [
        {
            "name": "Laptop",
            "price": 50000,
            "category": "Electronics"
        },
        {
            "name": "Shirt",
            "price": 1200,
            "category": "Clothing"
        },
        {
            "name": "Book",
            "price": 500,
            "category": "Education"
        }
    ]

    return JsonResponse(products, safe=False)
