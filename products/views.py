from django.shortcuts import render

# Create your views here.
from django.shortcuts import render

def product_list(request):
    context = {
        'items': [
            {'name': 'Premium Perfume Spray', 'price': '15,000 FRS'},
            {'name': 'Organic Mboa Spices Mix', 'price': '2,500 FRS'},
            {'name': 'Handcrafted Wooden Coffee Table', 'price': '45,000 FRS'},
        ]
    }
    return render(request, 'products/list.html', context)