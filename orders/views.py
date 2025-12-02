from django.shortcuts import render, redirect
from cart.models import Cart

def order_create(request):
    cart = None
    cart_id = request.session.get('cart_id')

    if cart_id:
        cart = Cart.object.get(id=cart_id)
        
        if not cart or not cart.item.exists():
            return redirect('cart:cart_detail')