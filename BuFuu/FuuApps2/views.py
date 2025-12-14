from django.shortcuts import render, get_object_or_404
from BuFuuApp.models import Carrito, ItemCarrito 


def boleta_view(request):
    carrito = Carrito.objects.get(user=request.user)
    items = ItemCarrito.objects.filter(carrito=carrito)

    total = 0 
    for item in items:
        item.total_producto = item.producto.precio * item.cantidad
        total += item.total_producto 

    return render(request, 'boleta.html', {
        'items': items,
        'total': total
    })