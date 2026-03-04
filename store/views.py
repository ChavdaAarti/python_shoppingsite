
from django.shortcuts import render
from .models import Product
from django.http import HttpResponse
from django.shortcuts import render, get_object_or_404
from django.shortcuts import render, get_object_or_404, redirect
from .models import Product, Category
from .serializers import ProductSerializer
from rest_framework.decorators import api_view
from rest_framework.response import Response
from .recommendation import get_recommendations

def home(request):
    products = Product.objects.all()
    categories = Category.objects.all()  

    return render(request, 'home.html', {
        'products': products,
        'categories': categories  
    })

def product_detail(request, id):
    product = Product.objects.get(id=id)

    related_products = get_recommendations(id)

    return render(request, 'product_detail.html', {
        'product': product,
        'related_products': related_products
    })

def add_to_cart(request, id):
    cart = request.session.get('cart', {})

    if str(id) in cart:
        cart[str(id)] += 1
    else:
        cart[str(id)] = 1

    request.session['cart'] = cart
    return redirect('cart')

def cart_view(request):
    cart = request.session.get('cart', {})
    products = Product.objects.filter(id__in=cart.keys())
    categories = Category.objects.all()

    cart_items = []
    total = 0

    for product in products:
        quantity = cart[str(product.id)]
        subtotal = product.price * quantity
        total += subtotal

        cart_items.append({
            'product': product,
            'quantity': quantity,
            'subtotal': subtotal
        })

    return render(request, 'cart.html', {
        'cart_items': cart_items,
        'total': total,
        'categories': categories
    })

    

def category_products(request, id):
    category = Category.objects.get(id=id)
    products = Product.objects.filter(category=category)
    categories = Category.objects.all()
    return render(request, 'category_products.html', {
        'category': category,
        'products': products,
        'categories': categories
    })


@api_view(['GET', 'POST'])
def product_api(request):

    if request.method == 'GET':
        products = Product.objects.all()
        serializer = ProductSerializer(products, many=True)
        return Response(serializer.data)

    elif request.method == 'POST':
        serializer = ProductSerializer(data=request.data)

        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data)

        return Response(serializer.errors)