from django.contrib import messages
from rest_framework.viewsets import ModelViewSet
from django.shortcuts import get_object_or_404, render, redirect
from .models import Carrito, Producto, ItemCarrito
from django.contrib.auth import login, logout, authenticate
from .forms import UserRegisterForm, ProductoForm
from django.contrib.auth.decorators import login_required
from django.contrib.admin.views.decorators import staff_member_required
from django.views.decorators.csrf import csrf_exempt
from django.views.decorators.http import require_POST
from .serializers import ProductoSerializer, CarritoSerializer, ItemCarritoSerializer

def inicio(request):
    return render(request, 'inicio.html')

def quienes_somos(request):
    return render(request, 'quienes_somos.html')

def register(request):
    if request.method == 'POST':
        form = UserRegisterForm(request.POST)
        if form.is_valid():
            user = form.save()
            messages.success(request, "¡Usuario creado con éxito!")
            return redirect('login')
    else:
        form = UserRegisterForm()

    return render(request, 'registration/register.html', {'form': form})

@require_POST
@login_required
@csrf_exempt
def agregar_al_carrito(request, producto_id):
    producto = get_object_or_404(Producto, id=producto_id)
    carrito, created = Carrito.objects.get_or_create(user=request.user)
    item_carrito, created = ItemCarrito.objects.get_or_create(carrito=carrito, producto=producto)

    if not created:
        item_carrito.cantidad += 1
        item_carrito.save()

    messages.success(request, f'Agregaste {producto.nombre} al carrito.')
    return redirect('menu')

@login_required
def carrito_compras(request):
    carrito, created = Carrito.objects.get_or_create(user=request.user)
    items = ItemCarrito.objects.filter(carrito=carrito)
    total = 0
    for item in items:
        item.total = item.producto.precio * item.cantidad  # Calcula el total por item
        total += item.total  # Acumula el total general

    return render(request, 'carrito.html', {'carrito': items, 'total': total})

@login_required
def eliminar_del_carrito(request, item_id):
    carrito = Carrito.objects.get(user=request.user)
    item = ItemCarrito.objects.get(id=item_id, carrito=carrito)
    item.delete()
    messages.success(request, 'Producto eliminado del carrito con éxito.')
    return redirect('carrito_compras')

@login_required
def simple_checkout(request):
    carrito, created = Carrito.objects.get_or_create(user=request.user)
    items = ItemCarrito.objects.filter(carrito=carrito)
    if request.method == 'POST':
        messages.success(request, 'Compra confirmada. Gracias por su compra.')
        return redirect('user_logout')

def user_login(request):
    if request.method == 'POST':
        username = request.POST['username']
        password = request.POST['password']
        user = authenticate(request, username=username, password=password)
        if user is not None:
            login(request, user)
            messages.success(request, f'Bienvenido, {username}!')
            return redirect('inicio')
        else:
            messages.error(request, 'Nombre de usuario o contraseña incorrectos.')
    return render(request, 'login.html')

@login_required
def user_logout(request):
    logout(request)
    return redirect('inicio')

def menu(request):
    productos = Producto.objects.all()

    # Preparar los datos para las estrellas
    for producto in productos:
        producto.estrellas_lista = ['⭐'] * producto.estrellas + ['☆'] * (5 - producto.estrellas)

    return render(request, 'menu.html', {'productos': productos})

@staff_member_required
def agregar_producto(request):
    if request.method == 'POST':
        form = ProductoForm(request.POST, request.FILES)

        if form.is_valid():
            form.save()
            messages.success(request, "Producto agregado con éxito.")
            return redirect('menu')
    else:
        form = ProductoForm()

    return render(request, 'agregar_producto.html', {'form': form})

@staff_member_required
def ver_api(request):
    return redirect('http://127.0.0.1:8000/api/productos/')

@login_required
@require_POST
def actualizar_cantidad(request, item_id):
    carrito = Carrito.objects.get(user=request.user)
    item = get_object_or_404(ItemCarrito, id=item_id, carrito=carrito)

    action = request.POST.get('action')

    if action == 'increase':
        item.cantidad += 1
    elif action == 'decrease' and item.cantidad > 1:  # Para evitar que la cantidad sea menor a 1
        item.cantidad -= 1

    item.save()
    messages.success(request, "Cantidad actualizada con éxito.")
    return redirect('carrito_compras')

def pagar(request):
    return render(request, 'pagar.html')

class ProductoViewSet(ModelViewSet):
    queryset = Producto.objects.all()
    serializer_class = ProductoSerializer

class ItemCarritoViewSet(ModelViewSet):
    queryset = ItemCarrito.objects.all()
    serializer_class = ItemCarritoSerializer

class CarritoViewSet(ModelViewSet):
    queryset = Carrito.objects.all()
    serializer_class = CarritoSerializer

@staff_member_required
def actualizar_estrellas(request, producto_id):
    producto = get_object_or_404(Producto, id=producto_id)
    
    if request.method == 'POST':
        action = request.POST.get('action')
        if action == 'increase' and producto.estrellas < 5:
            producto.estrellas += 1
        elif action == 'decrease' and producto.estrellas > 0:
            producto.estrellas -= 1
        producto.save()
        messages.success(request, f"Estrellas del producto {producto.nombre} actualizadas a {producto.estrellas}.")
    
    return redirect('menu')

# Vista para actualizar el nombre del producto
@staff_member_required
def actualizar_nombre(request, producto_id):
    producto = get_object_or_404(Producto, id=producto_id)

    if request.method == 'POST':
        nombre = request.POST.get('nombre')
        if nombre:
            producto.nombre = nombre
            producto.save()
            messages.success(request, f"El nombre del producto '{producto.nombre}' ha sido actualizado.")
    
    return redirect('menu')  # Redirigir al menú después de los cambios

# Vista para actualizar el precio del producto
@staff_member_required
def actualizar_precio(request, producto_id):
    producto = get_object_or_404(Producto, id=producto_id)

    if request.method == 'POST':
        precio = request.POST.get('precio')
        if precio:
            producto.precio = precio
            producto.save()
            messages.success(request, f"El precio del producto '{producto.nombre}' ha sido actualizado.")
    
    return redirect('menu')  # Redirigir al menú después de los cambios

@staff_member_required
def eliminar_producto(request, producto_id):
    producto = get_object_or_404(Producto, id=producto_id)
    producto.delete()
    messages.success(request, f"El producto '{producto.nombre}' ha sido eliminado.")
    return redirect('menu')